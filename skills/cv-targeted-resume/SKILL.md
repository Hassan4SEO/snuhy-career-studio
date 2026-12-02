---
name: cv-targeted-resume
description: "Use when the user wants to tailor a resume to one job opening. بالعربي: سيرة مخصصة لإعلان."
---

# Cv Targeted Resume · سيرة مخصصة لإعلان

## Workflow

Extract must-haves, select evidenced matches and track substantive changes back to the master profile.

Draft from confirmed facts and adapt scope to the intended reader.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

Use the [MIT-licensed tailoring adaptation](references/tailoring.md) when selecting and rewriting evidence.

## Deliverable

Targeted resume and evidence-backed changes.
