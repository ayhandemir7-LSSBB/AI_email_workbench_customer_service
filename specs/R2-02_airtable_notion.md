# R2-02 Airtable + Notion

**Outputs:** n8n/round2/queue_seed.csv, n8n/round2/notion_setup.md, Airtable section in n8n/round2/workflow_documentation.md

**Acceptance (each prints PASS/FAIL):**
- Field list = workbench_setup.md (as built 30 Nov) + Errors table
- Seed = 60 rows from spreekorb_emails_60.csv (email_id, subject, body, language, department = queue_intended 22/15/13/10, source queue, status New, no AI fields)
- Notion database "Spreekorb department reviews" columns
- No agent name or ID fields

**Checks:** reviewer, data-checker, compliance-checker

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
