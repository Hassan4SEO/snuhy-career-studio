---
name: ats-arabic-bidi
description: "Use when the user wants to test mixed Arabic and English resume extraction. بالعربي: ترتيب النص العربي."
---

# Ats Arabic Bidi · ترتيب النص العربي

## Workflow

Compare known Arabic phrases, English role names and dates against reference order without reversing strings heuristically.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Mixed-language extraction report.
