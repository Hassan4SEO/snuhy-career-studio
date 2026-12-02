---
name: cv-export-pdf
description: "Use when the user wants to export an approved resume to PDF. بالعربي: تصدير PDF."
---

# Cv Export Pdf · تصدير PDF

## Workflow

Use the bundled local browser exporter or a host renderer. Verify live text and expected anchors in the actual delivered PDF.

Produce files or clearly state which export actions the current host could verify.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

PDF and extraction outcome.
