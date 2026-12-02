---
name: ats-image-only-cv
description: "Use when the user wants to recover an image-based or scanned resume. بالعربي: سيرة مصوّرة."
---

# Ats Image Only Cv · سيرة مصوّرة

## Workflow

Separate OCR transcription from exact facts. Ask confirmation of low-confidence dates, numbers and names.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Reviewed text draft and missing evidence.
