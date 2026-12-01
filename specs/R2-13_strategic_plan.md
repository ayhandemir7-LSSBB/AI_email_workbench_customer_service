# R2-13 Strategic plan + GTM

**Outputs:** strategy/strategic_plan.md

**Acceptance (each prints PASS/FAIL):**
- Phases: POC → Pilot → Full deployment (optional: scale)
- Timeline and milestones
- Go-to-market (buyers, channel, pricing, differentiator)
- Stakeholder communication plan
- KPIs per phase (including what greenlights pilot → full deployment)
- Commercialisation model
- Carried items (Ayhan, 1 Dec 2026, D9): each item in the section Carried items below appears in the plan with phase, owner and the gate it blocks

**Checks:** reviewer

**Out of scope:** anything not listed above. Prompt v5 (n8n/triage_prompt.md), knowledgebase/01-04 and all Round 1 files stay frozen. No keys, no real personal data, no agent names or IDs (team level only, minimum group of 5).

## Carried items (must be in the plan; no separate cards)

| # | Item | Gate | Source |
|---|---|---|---|
| 1 | Login for all tabs: extend the Business review login (shared password, R2-06) to Email queue and Write or paste (Gradio auth or SSO) | Before any real use (pilot) | D7, D9; app/mvp_documentation.md |
| 2 | Art. 50(2) marking plan for the reply drafts: OpenAI watermark question, verbatim draft log, 200-token decision, counsel confirms | Before the pilot goes live | D9; compliance/eu_ai_act_compliance.md (Art. 50 transparency) |
| 3 | Prompt v6 sprint: priority wording; escalation of safety and legal cases (H6, H7); Product Support routing (examples from the tuning set only); saved-reply risks (12-hour promise, PayPal-only refund timing, care advice, missing sign-off); dev run, then one held-out run | Before the pilot | D5; evidence/stress_test.md, evidence/product_support_analysis.md, evidence/timing_test.md |
| 4 | Minimum group of 5 in the n8n flow (department review) | Before real agent data | D6 |
| 5 | Full DPIA review: DPO advice, ratings, works council, sign-off | Before real data | D8; compliance/dpia_draft.md |
| 6 | Threshold 0.55: test more off-topic emails (tuning set only) | Before rollout | evidence/stress_test.md |
| 7 | Training before use (Art. 4), with the team guide | Before the pilot | compliance/eu_ai_act_compliance.md (Annex A2) |
| 8 | Department review shows Escalations 0 next to legal and data protection reasons: fix and re-test | Before real use | board.md, R2-05 note |
| 9 | Confirm the n8n region; employee-data legal basis with the DPO | Before real data | compliance/gdpr_documentation.md |
