---
name: ats-contact-visibility
description: "Use when the user wants to check whether resume contact fields survive extraction. بالعربي: ظهور بيانات التواصل."
---

# Ats Contact Visibility · ظهور بيانات التواصل

## Workflow

Check supplied approved email and link anchors in the body versus header or footer subtleties.

Use observable extraction and formatting evidence. A local parser result describes that extraction run.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

From the plugin root run: python scripts/cvtool.py audit FILE --expect ANCHORS.json --output REPORT.json. ANCHORS.json is a UTF-8 JSON array in expected order. Cite the method, checked fields and warnings. With no runtime, label any result a structural review and state which extraction tests remain open.

## Deliverable

Contact extraction evidence.
