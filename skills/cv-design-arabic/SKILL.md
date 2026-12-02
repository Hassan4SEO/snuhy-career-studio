---
name: cv-design-arabic
description: "Use when the user wants to design an Arabic right-to-left CV. بالعربي: تصميم سيرة عربية."
---

# Cv Design Arabic · تصميم سيرة عربية

## Workflow

Set RTL at paragraph level, isolate LTR strings, retain readable dates and verify extraction of representative names and titles.

Design for the brief, language and delivery format. Inspect the rendered output where available.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Arabic Word or HTML document and QA notes.
