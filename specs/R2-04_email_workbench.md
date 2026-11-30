# R2-04 Email Workbench

**Outputs:** Section in n8n/round2/workflow_documentation.md, workbench_setup.md updated to 2 workflows (+ final exports by Ayhan)

**Acceptance (each prints PASS/FAIL):**
- Intakes /queue, /paste, n8n test form
- Main line email > draft > guide > one response
- /rewrite and /save after the response
- Header auth
- Prompt v5 unchanged
- Code checks
- Threshold gives "No matching procedure"
- Saved draft or guide reused
- Links only from the retrieved procedure
- In progress released after 30 min
- Error workflow linked
- No keys
- No node names with a "1" suffix on the main line

**Checks:** reviewer, compliance-checker

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
