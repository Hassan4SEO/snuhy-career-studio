---
name: cv-builder
description: "Use when the user wants to write a new resume from a confirmed profile. بالعربي: إنشاء سيرة من الصفر."
---

# Cv Builder · إنشاء سيرة من الصفر

## Workflow

Choose sections for the target audience. Draft strongest recent proof first and return gaps for approval before adding facts.

Draft from confirmed facts and adapt scope to the intended reader.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Complete resume draft suitable for export.
