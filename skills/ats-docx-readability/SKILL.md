---
name: ats-docx-readability
description: "Use when the user wants to inspect DOCX resume structure and extracted text. بالعربي: قراءة ملف Word."
---

# Ats Docx Readability · قراءة ملف Word

## Workflow

Check contact location, columns, tables and text boxes. Compare reading order to the intended source.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

DOCX structure report.
