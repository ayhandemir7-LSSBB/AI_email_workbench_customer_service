# R2-03 How-to upload

**Outputs:** The "Upload How-to PDFs" part of n8n/round2/spreekorb_email_workbench.json (Ayhan's export), section in n8n/round2/workflow_documentation.md

**Acceptance (each prints PASS/FAIL):**
- 26 chunks with procedure_id, department, title, source_pdf
- Index spreekorb-howto, namespace howto
- Runs once, not per email
- No keys

**Checks:** reviewer, compliance-checker

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
