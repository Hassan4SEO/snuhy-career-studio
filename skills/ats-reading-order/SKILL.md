---
name: ats-reading-order
description: "Use when the user wants to check columns and section order against expected markers. بالعربي: ترتيب القراءة."
---

# Ats Reading Order · ترتيب القراءة

## Workflow

Compare ordered anchors and explain missing, duplicated or repositioned markers.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Reading-order comparison.
