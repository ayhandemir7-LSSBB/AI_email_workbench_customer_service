# R2-00 Round 2 setup

**Outputs:** notebooks/R2-00_round2_setup.ipynb; folders app/, poc/, compliance/, presentation/, evidence/ (.gitkeep); knowledgebase/howto_index.csv; AGENTS.md; decisions/decision_log.md; .env.example; board.md; specs/R2-00 to R2-15

**Acceptance (each prints PASS/FAIL):**
- Folders app/, poc/, compliance/, presentation/, evidence/ exist, each with .gitkeep
- knowledgebase/howto_index.csv: 26 rows (procedure_id, department, title, source_pdf, links, seed_topics), 14 seed topics mapped, every https://ops.spreekorb.example link in the 4 how-to .md files is in the index
- AGENTS.md (Round 2 project, stack, repo map, ops-link rule), decision log (3 rows), .env.example (N8N_WEBHOOK_BASE_URL, N8N_WEBHOOK_SECRET), board.md (Round 2 section) updated
- Specs R2-00 to R2-15 written
- Other files unchanged

**Checks:** reviewer

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
