---
name: cv-client-design-proof
description: "Use when the user wants to present resume design directions to a client. بالعربي: عرض تصميم للعميل."
---

# Cv Client Design Proof · عرض تصميم للعميل

## Workflow

Show two materially different layouts with identical approved facts. Explain target audience, reading order and export implications.

Support people offering CV review or design to clients. Keep each client's evidence and outputs isolated.

Use confirmed facts and the user's language. Flag any significant unsupported information for confirmation.

For a file from confirmed facts run: python scripts/cvtool.py build PROFILE.json OUTPUT.docx --theme classic. See [the profile example](../../examples/mixed-profile.json). Themes are classic, modern and editorial. The same writer accepts .html or .pdf. Inspect the saved file and run a final ATS check.

Keep client records separate. Public examples require synthetic or explicitly approved data. Prepare outgoing messages as drafts until authorized.

Use the same confirmed profile for both directions and label each file with its variant. Describe the tradeoffs for scanning, editing and print.

## Deliverable

Design proof and feedback form.
