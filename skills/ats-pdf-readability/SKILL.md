---
name: ats-pdf-readability
description: "Use when the user wants to test whether a resume PDF exposes usable text. بالعربي: قراءة ملف PDF."
---

# Ats Pdf Readability · قراءة ملف PDF

## Workflow

Check each page for extractable text. Flag image-only and mixed pages and retain per-page order.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Page-by-page PDF extraction result.
