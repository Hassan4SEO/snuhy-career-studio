---
name: cv-design-ats-classic
description: "Use when the user wants to design a clean single-column resume. بالعربي: قالب تقليدي قابل للقراءة."
---

# Cv Design Ats Classic · قالب تقليدي قابل للقراءة

## Workflow

Lay out the document body with real text, section headings and consistent dates. Keep critical content in reading order.

Design for the brief, language and delivery format. Inspect the rendered output where available.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

## Deliverable

Single-column template and editable CV.
