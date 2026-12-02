---
name: cv-export-html
description: "Use when the user wants to make a self-contained HTML CV. بالعربي: تصدير HTML."
---

# Cv Export Html · تصدير HTML

## Workflow

Use built-in HTML layout and internal CSS. Keep phone, email and live links scoped to the selected distribution.

Produce files or clearly state which export actions the current host could verify.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Standalone HTML and preview instructions.
