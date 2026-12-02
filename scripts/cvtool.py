"""Render a verified CV or inspect a supplied CV locally."""
import argparse
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from xml.etree import ElementTree as XML
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile

WORD = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{" + WORD + "}"
THEMES = {
    "classic": ("243044", "332F2B", 26, 11),
    "modern": ("0B6259", "263539", 30, 11),
    "editorial": ("693C37", "302720", 32, 11),
}
RTL = re.compile(r"[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff]")


def read_profile(path):
    profile = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(profile, dict):
        raise ValueError("The profile must be a JSON object.")
    for key in ("name", "headline"):
        if not isinstance(profile.get(key), str) or not profile[key].strip():
            raise ValueError(f"{key} must be a nonempty string.")
    if profile.get("language", "en") not in {"ar", "en"}:
        raise ValueError("language must be ar or en. Mixed text is supported in either.")
    if profile.get("paper", "A4") not in {"A4", "Letter"}:
        raise ValueError("paper must be A4 or Letter.")
    sections = profile.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("sections must be a nonempty array.")
    contact = profile.get("contact", [])
    if not isinstance(contact, list) or any(not isinstance(item, str) for item in contact):
        raise ValueError("contact must be an array of strings.")
    for section in sections:
        if not isinstance(section, dict) or not isinstance(section.get("heading"), str):
            raise ValueError("Each section must have a heading.")
        entries = section.get("entries")
        if not isinstance(entries, list):
            raise ValueError("Each section must have an entries array.")
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError("Each entry must be an object.")
            for key in ("title", "meta"):
                if not isinstance(entry.get(key, ""), str):
                    raise ValueError(f"Entry {key} must be a string.")
            bullets = entry.get("bullets", [])
            if not isinstance(bullets, list) or any(not isinstance(bullet, str) for bullet in bullets):
                raise ValueError("bullets must be an array of strings.")
    return profile


def blocks(profile):
    yield "name", profile["name"]
    yield "headline", profile["headline"]
    if profile.get("contact"):
        yield "contact", " | ".join(profile["contact"])
    for section in profile["sections"]:
        yield "heading", section["heading"]
        for entry in section["entries"]:
            for field in ("title", "meta"):
                if entry.get(field):
                    yield field, entry[field]
            for bullet in entry.get("bullets", []):
                yield "bullet", bullet


def html_cv(profile, theme):
    accent, ink, title_size, size = THEMES[theme]
    language = profile.get("language", "en")
    direction = "rtl" if language == "ar" else "ltr"
    paper = profile.get("paper", "A4")
    tags = {"name": "h1", "heading": "h2", "title": "h3", "bullet": "li"}
    content = []
    in_list = False
    for kind, value in blocks(profile):
        if kind == "bullet" and not in_list:
            content.append("<ul>")
            in_list = True
        elif kind != "bullet" and in_list:
            content.append("</ul>")
            in_list = False
        tag = tags.get(kind, "p")
        if kind == "contact":
            safe_value = " | ".join(f'<bdi dir="auto">{html.escape(item)}</bdi>' for item in profile["contact"])
        else:
            safe_value = html.escape(value)
        content.append(f'<{tag} class="{kind}" dir="auto">{safe_value}</{tag}>')
    if in_list:
        content.append("</ul>")
    return f"""<!doctype html>
<html lang="{language}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{html.escape(profile["name"])}</title>
<style>
@page {{ size: {paper}; margin: 15mm 16mm; }}
body {{ color: #{ink}; max-width: 46rem; margin: 2rem auto; padding: 0 1rem;
 font: {size}pt/1.45 Arial, Tahoma, sans-serif; overflow-wrap: anywhere; }}
h1 {{ color: #{accent}; font-size: {title_size}pt; margin: 0; line-height: 1.15; }}
h2 {{ color: #{accent}; font-size: 13pt; margin: 1.15em 0 .38em;
 border-block-end: 1px solid #{accent}; break-after: avoid; }}
h3 {{ font-size: 11pt; margin: .6em 0 0; break-after: avoid; }}
p {{ margin: .2em 0; }}
.headline {{ font-weight: bold; }}
.contact, .meta {{ font-size: 10pt; }}
html[dir="rtl"] :is(.contact, .meta) {{ text-align: right; }}
.meta {{ break-after: avoid; }}
ul {{ margin: .22em 0 .45em; padding-inline-start: 1.35em; }}
li {{ margin: .2em 0; break-inside: avoid; }}
body.modern h1 {{ border-inline-start: .16em solid #{accent}; padding-inline-start: .3em; }}
body.modern h2 {{ border-block-end-style: dashed; }}
body.editorial h1 {{ letter-spacing: .015em; }}
body.editorial h2 {{ background: #f3e9e2; border: 0; padding: .18em .45em; }}
@media print {{ body {{ max-width: none; margin: 0; padding: 0; }} }}
</style></head>
<body class="{theme}"><main>{''.join(content)}</main></body></html>
"""


def word_cv(profile, theme, output):
    accent, ink, title_size, size = THEMES[theme]
    paragraphs = []
    for kind, value in blocks(profile):
        rtl = bool(RTL.search(value))
        color = accent if kind in {"name", "heading"} else ink
        point_size = {"name": title_size, "heading": 13, "meta": 10, "contact": 10}.get(kind, size)
        style = {"name": "Title", "heading": "Heading1", "title": "Heading2"}.get(kind)
        style_xml = f'<w:pStyle w:val="{style}"/>' if style else ""
        rtl_alignment = rtl or (kind in {"contact", "meta"} and profile.get("language") == "ar")
        alignment = "right" if rtl_alignment else "left"
        rtl_xml = "<w:bidi/>" if rtl else ""
        keep_next = "<w:keepNext/>" if kind in {"name", "heading", "title", "meta"} else ""
        before = 230 if kind == "heading" else 80 if kind == "title" else 0
        bold = "<w:b/><w:bCs/>" if kind in {"name", "heading", "title", "headline"} else ""
        text = ("• " if kind == "bullet" else "") + value
        # Word uses separate complex-script fonts and sizes for Arabic.
        runs = []
        for part in re.split(r"([A-Za-z0-9@./_+%-][A-Za-z0-9@./_+%:-]*)", text):
            if not part:
                continue
            run_rtl = "<w:rtl/>" if RTL.search(part) else ""
            safe = html.escape(part, quote=False)
            runs.append(f'<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>'
                        f'{bold}<w:color w:val="{color}"/><w:sz w:val="{point_size * 2}"/>'
                        f'<w:szCs w:val="{point_size * 2}"/>{run_rtl}</w:rPr>'
                        f'<w:t xml:space="preserve">{safe}</w:t></w:r>')
        paragraphs.append(f'<w:p><w:pPr>{style_xml}{keep_next}{rtl_xml}<w:spacing w:before="{before}" '
                          f'w:after="65"/><w:jc w:val="{alignment}"/></w:pPr>{"".join(runs)}</w:p>')
    page_w, page_h = (12240, 15840) if profile.get("paper") == "Letter" else (11906, 16838)
    doc = (f'<w:document xmlns:w="{WORD}"><w:body>{"".join(paragraphs)}<w:sectPr>'
           f'<w:pgSz w:w="{page_w}" w:h="{page_h}"/>'
           '<w:pgMar w:top="850" w:right="900" w:bottom="850" w:left="900" '
           'w:header="0" w:footer="0" w:gutter="0"/></w:sectPr></w:body></w:document>')
    styles = (f'<w:styles xmlns:w="{WORD}">'
              '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/></w:style>'
              '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>'
              '<w:pPr><w:outlineLvl w:val="0"/></w:pPr></w:style>'
              '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>'
              '<w:pPr><w:outlineLvl w:val="1"/></w:pPr></w:style></w:styles>')
    rels_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    rel_kind = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    content_types = """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", f'<Relationships xmlns="{rels_ns}"><Relationship Id="rId1" Type="{rel_kind}officeDocument" Target="word/document.xml"/></Relationships>')
        archive.writestr("word/_rels/document.xml.rels", f'<Relationships xmlns="{rels_ns}"><Relationship Id="rId1" Type="{rel_kind}styles" Target="styles.xml"/></Relationships>')
        archive.writestr("word/document.xml", doc)
        archive.writestr("word/styles.xml", styles)


def render_pdf(profile, theme, output, browser):
    candidates = ["chromium", "chromium-browser", "google-chrome", "msedge"]
    for key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if path := os.environ.get(key):
            candidates.extend(str(Path(path) / subpath) for subpath in
                              ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"))
    if browser is None:
        browser = next((shutil.which(item) or item for item in candidates
                        if shutil.which(item) or Path(item).is_file()), None)
    if browser is None:
        raise ValueError("PDF export needs local Chrome, Chromium or Edge. Use --browser or export HTML and print it.")
    with tempfile.TemporaryDirectory() as temporary:
        workspace = Path(temporary)
        source = workspace / "cv.html"
        source.write_text(html_cv(profile, theme), encoding="utf-8")
        pdf = workspace / "export.pdf"
        run = subprocess.run([browser, "--headless", "--disable-gpu", f"--user-data-dir={workspace / 'browser'}",
                              "--no-pdf-header-footer", f"--print-to-pdf={pdf}", source.as_uri()],
                             capture_output=True, timeout=50, check=False)
        if run.returncode or not pdf.is_file():
            raise ValueError("The browser did not create a PDF. Export HTML and print it with headers and footers disabled.")
        output.write_bytes(pdf.read_bytes())


def read_docx(path):
    warnings = []
    with ZipFile(path) as archive:
        part = archive.getinfo("word/document.xml")
        if part.file_size > 16_000_000:
            raise ValueError("The Word document XML is too large for this verifier.")
        root = XML.fromstring(archive.read(part))
        body = root.find(W + "body")
        if body is None:
            raise ValueError("The Word file has no body.")
        checks = (
            (f".//{W}tbl", "The main body contains tables. Check the order in the extract."),
            (f".//{W}txbxContent", "Text boxes may be read out of order or omitted by some parsers."),
            (f".//{W}drawing", "The body contains drawings. Text embedded in images is outside this extraction."),
        )
        for pattern, warning in checks:
            if body.find(pattern) is not None:
                warnings.append(warning)
        if any(int(part.get(W + "num", "1")) > 1 for part in body.iter(W + "cols")) or any(
            part.find(W + "col") is not None for part in body.iter(W + "cols")
        ):
            warnings.append("The layout declares multiple columns. Check reading order.")
        if any(re.fullmatch(r"word/(header|footer)\d*\.xml", name) for name in archive.namelist()):
            warnings.append("Header or footer parts exist and are outside the body extract.")
        paragraphs = []
        for paragraph in body.iter(W + "p"):
            value = "".join(node.text or "" for node in paragraph.iter(W + "t"))
            if value.strip():
                paragraphs.append(value)
        return ["\n".join(paragraphs)], warnings, "OOXML body text"


def read_pdf(path):
    if path.stat().st_size > 25_000_000:
        raise ValueError("The PDF is too large for this local verifier.")
    try:
        from pypdf import PdfReader
    except ImportError:
        raise ValueError("PDF inspection requires the free pypdf package. See requirements.txt.") from None
    reader = PdfReader(path)
    if reader.is_encrypted:
        raise ValueError("The PDF is encrypted. Supply a decrypted copy for inspection.")
    if len(reader.pages) > 50:
        raise ValueError("Limit PDF inspections to 50 pages per document.")
    pages = []
    warnings = []
    for index, page in enumerate(reader.pages, 1):
        stream = page.get_contents()
        if stream is not None and len(stream.get_data()) > 20_000_000:
            raise ValueError(f"Page {index} has a large decompressed content stream.")
        value = page.extract_text() or ""
        pages.append(value)
        if len(value.strip()) < 10:
            warnings.append(f"Page {index} has little or no extractable text. Check for a scan or outlined text.")
    return pages, warnings, "pypdf text extraction"


def normalize(text, allow_arabic_variant=False):
    # Chromium may emit alternate yeh and heh glyph code points.
    # Relax only the observed presentation forms and disclose the result.
    if allow_arabic_variant:
        text = text.translate(str.maketrans("\ufbfc\ufbfd\ufbfe\ufbff\ufbaa\ufbab\ufbac\ufbad", "ييييهههه"))
    text = unicodedata.normalize("NFKC", text)
    text = "".join(char for char in text if unicodedata.category(char) != "Cf")
    return " ".join(text.split())


def verify(path, anchors):
    extension = path.suffix.lower()
    if extension == ".docx":
        pages, warnings, method = read_docx(path)
    elif extension == ".pdf":
        pages, warnings, method = read_pdf(path)
    elif extension == ".txt":
        pages, warnings, method = [path.read_text(encoding="utf-8-sig")], [], "UTF-8 text"
    else:
        raise ValueError("Inspection supports PDF, DOCX and UTF-8 TXT.")
    flattened = normalize("\n".join(pages)).casefold()
    relaxed = normalize("\n".join(pages), allow_arabic_variant=True).casefold()
    if not flattened:
        warnings.append("No extractable body text was observed.")
    hits = []
    previous_end = 0
    for anchor in anchors:
        needle = normalize(anchor).casefold()
        if not needle:
            raise ValueError("Expected anchors must contain visible text.")
        anywhere = flattened.find(needle)
        forward = flattened.find(needle, previous_end)
        used_variant = False
        if forward < 0 and relaxed != flattened:
            relaxed_forward = relaxed.find(needle, previous_end)
            if relaxed_forward >= 0:
                forward = relaxed_forward
                used_variant = True
            elif anywhere < 0:
                anywhere = relaxed.find(needle)
        status = ("in_order_with_glyph_variant" if used_variant else "in_order" if forward >= 0
                  else "out_of_order" if anywhere >= 0 else "missing")
        if forward >= 0:
            previous_end = forward + len(needle)
        located = next((index for index, page in enumerate(pages, 1)
                        if needle in normalize(page, allow_arabic_variant=used_variant).casefold()), None)
        hits.append({"expected": anchor, "status": status, "text_position": forward if forward >= 0 else
                     anywhere if anywhere >= 0 else None, "unit": located})
    if any(hit["status"] == "in_order_with_glyph_variant" for hit in hits):
        warnings.append("Some matches require normalization of alternate Arabic presentation glyphs. Check the raw text.")
    return {"file": path.name, "method": method,
            "scope": "Local extraction and formatting indicators. Employer ranking and acceptance are outside this test.",
            "extractable": bool(flattened), "extraction_units": len(pages), "warnings": warnings,
            "anchors": hits, "extracts": [{"unit": index, "text": page} for index, page in enumerate(pages, 1)]}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Render a confirmed JSON profile")
    build.add_argument("profile", type=Path)
    build.add_argument("output", type=Path)
    build.add_argument("--theme", choices=THEMES, default="classic")
    build.add_argument("--browser")
    audit = commands.add_parser("audit", help="Inspect the contents of a final PDF, DOCX or TXT")
    audit.add_argument("document", type=Path)
    audit.add_argument("--expect", type=Path, help="UTF-8 JSON array of expected strings in reading order")
    audit.add_argument("--output", type=Path, help="Write JSON report here")
    args = cli.parse_args()
    try:
        if args.command == "audit":
            if args.output and args.output.resolve() in {args.document.resolve(), args.expect.resolve() if args.expect else None}:
                raise ValueError("Choose a report filename distinct from the document and anchors file.")
            anchors = json.loads(args.expect.read_text(encoding="utf-8-sig")) if args.expect else []
            if not isinstance(anchors, list) or any(not isinstance(anchor, str) for anchor in anchors):
                raise ValueError("Expected anchors must be a JSON array of strings.")
            report = json.dumps(verify(args.document, anchors), ensure_ascii=False, indent=2)
            if args.output:
                args.output.write_text(report + "\n", encoding="utf-8")
            else:
                sys.stdout.buffer.write((report + "\n").encode("utf-8"))
            return
        if args.profile.resolve() == args.output.resolve():
            raise ValueError("Choose an output file distinct from the input profile.")
        profile = read_profile(args.profile)
        suffix = args.output.suffix.lower()
        if suffix == ".docx":
            word_cv(profile, args.theme, args.output)
        elif suffix == ".pdf":
            render_pdf(profile, args.theme, args.output, args.browser)
        elif suffix == ".html":
            args.output.write_text(html_cv(profile, args.theme), encoding="utf-8")
        else:
            raise ValueError("Use a .docx, .html or .pdf output filename.")
    except (ValueError, OSError, KeyError, BadZipFile, XML.ParseError, subprocess.SubprocessError) as exc:
        cli.exit(2, f"cvtool: {exc}\n")


if __name__ == "__main__":
    main()
