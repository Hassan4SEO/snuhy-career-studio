---
name: ats-final-preflight
description: "Use when the user wants to check a final set of resume deliverables. بالعربي: مراجعة الملف قبل الإرسال."
---

# Ats Final Preflight · مراجعة الملف قبل الإرسال

## Workflow

Verify actual format, page count where observable, extraction anchors and approved contact facts across variants.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Delivery checklist with pass, issue and unable-to-check rows.
