---
name: ats-before-after
description: "Use when the user wants to compare original and corrected resume exports. بالعربي: اختبار قبل وبعد."
---

# Ats Before After · اختبار قبل وبعد

## Workflow

Run the same parser and anchors on both files. Identify repaired checks and any regressions.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Before and after comparison.
