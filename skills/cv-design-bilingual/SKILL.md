---
name: cv-design-bilingual
description: "Use when the user wants to design a bilingual CV and its language variants. بالعربي: تصميم سيرة ثنائية اللغة."
---

# Cv Design Bilingual · تصميم سيرة ثنائية اللغة

## Workflow

Choose separate language files by default when usable. If one file is required, validate each language block and mixed-language anchor.

Design for the brief, language and delivery format. Inspect the rendered output where available.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Matched Arabic and English designs or validated combined file.
