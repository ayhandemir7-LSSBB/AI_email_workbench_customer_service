# R2-06 Gradio app

**Outputs:** app/app.py, app/ui_style.py, requirements.txt update, Render settings in docs

**Acceptance (each prints PASS/FAIL):**
- Tab 1 queue, tab 2 write or paste, tab 3 business review
- Left email + draft, right guide
- Approve / Edit / Reject only after the response
- Guide feedback optional
- Notion link on the report
- Webhook calls only (no business logic)
- N8N_WEBHOOK_BASE_URL + N8N_WEBHOOK_SECRET from env
- 0.0.0.0 + PORT
- "AI draft, a person decides" label

**Checks:** reviewer

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
