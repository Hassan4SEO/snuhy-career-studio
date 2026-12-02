---
name: ats-check
description: "Use when the user wants to inspect the final resume PDF, DOCX or text. بالعربي: اختبار قراءة ATS."
---

# Ats Check · اختبار قراءة ATS

## Workflow

Run the bundled verifier and expose extracted text, order, missing reference anchors and limitations. Keep job fit outside this test.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Parse report with evidence, severity and fixes.
