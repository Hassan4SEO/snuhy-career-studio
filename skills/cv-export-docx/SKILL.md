---
name: cv-export-docx
description: "Use when the user wants to export approved CV text as editable DOCX. بالعربي: تصدير Word."
---

# Cv Export Docx · تصدير Word

## Workflow

Use bundled exporter or host document tooling. Keep content in body and verify the saved file from disk.

Produce files or clearly state which export actions the current host could verify.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Editable DOCX with check results.
