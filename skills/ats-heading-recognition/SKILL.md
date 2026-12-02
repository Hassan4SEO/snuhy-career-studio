---
name: ats-heading-recognition
description: "Use when the user wants to check section labels in extracted CV text. بالعربي: تمييز عناوين الأقسام."
---

# Ats Heading Recognition · تمييز عناوين الأقسام

## Workflow

Identify visible headings that disappear, merge into paragraphs or lack a clear structural relationship.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Section heading diagnostics.
