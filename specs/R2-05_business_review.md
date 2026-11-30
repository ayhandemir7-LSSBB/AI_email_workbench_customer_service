# R2-05 UC2 Business review

**Outputs:** n8n/round2/spreekorb_business_review.json (built in chat, exported by Ayhan), docs section

**Acceptance (each prints PASS/FAIL):**
- Department or All
- Total, pending, finished
- Approved / edited / rejected rates
- Avg edit count
- Time saved (measured handling_seconds and the cost_estimation scenario, labelled)
- Top reasons, priority mix, escalations
- Guide usefulness + why themes
- "What agents changed" (edit prompts and reviewer notes, aggregated)
- 3 recommendations from aggregates only
- Saved to Notion, URL returned
- Business leads only

**Checks:** reviewer, compliance-checker

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).
