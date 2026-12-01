# Use case definition: Spreekorb email customer service (R2-01)

Spreekorb is an invented company: Berlin e-commerce, about 500 people, no AI yet. All emails used so far are synthetic. Labels: computed (Shopzilla, public proxy data of another company), synthetic, measured, estimate, target (proposed).

Structure: the seven top-level sections follow the official deliverable list (use case document). Content from the first version keeps its wording; Annex A1 shows where each old section is now.

## Business problem statement

Email has the least satisfied customers: 73.5% of email CSAT scores are 4-5, against Inbound 82.7% and Outcall 83.2% (computed proxy, research/sector_research.md). First response by email is slow: median 31 h, and only 58% within 24 h (synthetic, research/sector_research.md), while German shoppers expect a reply within 24 h (eDesk, cited in research/sector_research.md). The business sees the scores, not the reasons: only 34.1% of email contacts have a customer remark (computed proxy, research/sector_research.md), so root causes stay invisible to the business leads. Agents sort and write every email by hand (research/use_cases.md), at about 15 min per email (estimate, no measured basis, cost_estimation/cost_analysis.md), for about 3,017 emails per month (computed proxy, busiest month, research/sector_research.md). The CEO, Chleo, fears AI is a black box, so any solution has to be visible and keep a person in charge.

### Facts behind the problem

Email has the least satisfied customers, and first response today is slow (synthetic). The business sees the scores, not the reasons. The CEO, Chleo, fears AI is a black box.

| Fact | Value | Label | Source |
|---|---|---|---|
| Email CSAT (share of 4-5 scores) | 73.5%, vs Inbound 82.7%, Outcall 83.2% | computed (proxy) | research/sector_research.md |
| Weakest category | Cancellation 60.9% (n=64) | computed (proxy) | dashboard/dashboard_documentation.md |
| First response today | median 31 h, 58% within 24 h | synthetic | research/sector_research.md |
| Email volume | about 3,017 per month (busiest month) | computed (proxy) | research/sector_research.md |
| Root causes hidden | 34.1% of email contacts have a customer remark | computed (proxy) | research/sector_research.md |
| Manual time per email | 15 min | estimate, no measured basis | cost_estimation/cost_analysis.md |
| Staff readiness | 56% would use an AI draft assistant; top reason against: "need training" (24 answers) | synthetic | dashboard/dashboard_documentation.md |

## Company profile

*Invented company for the case study.* Spreekorb is not a real company; its own volume, SLA and CSAT do not exist, so the figures above use Shopzilla (proxy), synthetic values and proposed targets, each labelled (research/sector_research.md).

| Item | Spreekorb | Source |
|---|---|---|
| Industry | E-commerce (online retail), Berlin | research/sector_research.md |
| Size | About 500 employees: a large company (an EU SME has fewer than 250 employees, Commission Recommendation 2003/361/EC) | research/sector_research.md |
| Customer service | A customer service team; focus on the email channel, first response time (SLA) and CSAT. Emails go to 4 queues: Customer Service, Product Support, Billing and Payments, Returns and Exchanges | research/sector_research.md |
| Current state | No AI in use yet; agents sort and write every email by hand | decisions/decision_log.md (D0); research/use_cases.md |
| Leadership | CEO Chleo fears AI is a black box, so trust and transparency come first in every proposal | research/sector_research.md |
| Co-determination | A works council (Betriebsrat) must be involved in tools that can monitor staff; the works agreement on AI is a draft, not signed | research/sector_research.md; knowledgebase/source/04_works_agreement_ai.md |

## Proposed AI solution and system type

**System type:** human-in-the-loop assistant: generative drafting plus retrieval (RAG) and workflow automation. Not an autonomous agent; nothing is sent automatically. EU AI Act: not high-risk while the red lines hold (no per-agent use, no auto-send), treated as limited risk (Art. 50 transparency) as a precaution (our assessment, not legal advice, counsel confirms; compliance/eu_ai_act_compliance.md, Risk classification + step-by-step reasoning).

### Components

| Part | What it does | Source |
|---|---|---|
| AI draft (UC1) | gpt-4o-mini with prompt v5 (n8n/triage_prompt.md, frozen) returns language, queue, priority, reason and a draft reply | langsmith/monitoring_note.md; decisions/decision_log.md (D5) |
| Code checks | Length, sign-off, em dash, banned phrases, placeholders; link allowlist; shown as flags | compliance/eu_ai_act_compliance.md |
| How-to guide (RAG, UC1) | Search text = queue + reason + subject + draft; Pinecone index spreekorb-howto + Cohere rerank + 1 LLM call, over the 4 how-to PDFs; links allowed by code; for agents only | decisions/decision_log.md (D3, D4) |
| Workflows | n8n: Spreekorb Email Workbench, Spreekorb Error Handler, and the UC2 Business Review as a separate workflow | decisions/decision_log.md (D4) |
| App | Gradio on Render (EU region): Email queue, Write or paste, Business review (shared password) | decisions/decision_log.md (D7); compliance/gdpr_documentation.md |
| Log | Airtable: one row per email (status, edits, final reply, guide feedback, handling time) and an Errors table; no agent name or ID | compliance/gdpr_documentation.md; knowledgebase/source/04_works_agreement_ai.md |
| Department review (UC2) | Notion page per department or All; figures counted in code, AI writes the summary, themes and 3 recommendations | decisions/decision_log.md (D3); compliance/eu_ai_act_compliance.md |
| Team view (UC3) | Pitched only, not built | feedback/round1_decision.md |
| Monitoring | LangSmith trace per draft: prompt version, output, time, tokens and cost | langsmith/monitoring_note.md |

### Use cases

| Use case | AI does | Human decides | Round 2 status |
|---|---|---|---|
| UC1 Agent workbench | Email > AI draft (prompt v5) with queue, priority and flags > how-to guide from the department PDF (Pinecone + Cohere, threshold 0.55) | Agent: Approve, Edit by prompt (tone only) or Reject | Built |
| UC2 Department review | Figures counted in code; AI writes summary, "What agents changed" and 3 recommendations from aggregates | Business leads decide what to act on | Built (Notion, department or All, business leads only); intended for business leads: the Business review tab has one shared demo password (D7), Notion page access to be restricted before real use |
| UC3 Team view | CSAT, response time and AI adoption intent per team, minimum group of 5 agents (works agreement draft, section 4) | Team leads, only after works council agreement | Pitched only; needs works council agreement first |

Source: decisions/decision_log.md (D3).

### Human in the loop

- **Nothing is sent automatically.** Drafts are labelled "AI draft, a person decides."
- **Every draft is approved, edited or rejected by a person.** Edit by prompt never adds a promise, amount or fact.
- **Guide links are for agents only**, never in a customer reply; code keeps only links from the retrieved procedure.
- **Code checks are shown as flags**, never fixed silently. Below 0.55: "No matching procedure. Ask your team lead before you act."
- **Critical cases escalate.** In the stress test the v5 draft missed both critical escalations, H6 (safety) and H7 (legal); the guide caught both (PS-06, CS-07; evidence/stress_test_results.csv).
- **Correction (compliance check):** the guide flags critical cases; the v5 draft does not escalate reliably, so the agent reads every draft (prompt v6 escalation fix in the GTM next sprint, D5). The workbench code checks test form (length, sign-off, em dash, banned phrases, placeholders, link allowlist), not facts (compliance/eu_ai_act_compliance.md, Annex A3).
- **Scores rate the AI drafts, never agents** (langsmith/monitoring_note.md). Prepared for works council review; no compliance claim.

## Key stakeholders and interests

| Stakeholder | Interest | Concern | How the solution answers it |
|---|---|---|---|
| CEO Chleo | Faster first response and better email CSAT | AI as a black box | Every draft can be opened: email, prompt version, cited policy sections, time and cost (langsmith/monitoring_note.md); a person decides every email; every number carries a label |
| CS agents | Less time on routine replies | Being monitored or judged; "need training" is the top reason against (synthetic, dashboard/dashboard_documentation.md) | Approve, edit or reject. Per the works agreement draft 0.3 (not signed): reject without a reason, use voluntary in the pilot, training before use (planned, not delivered yet) (knowledgebase/source/04_works_agreement_ai.md, sections 3, 4, 6; compliance/eu_ai_act_compliance.md, Annex A2). No agent name or ID stored, but per-email timestamps (locked_at, decided_at, handling_seconds) are employee data, because shift plans can link a timestamp to a person (compliance/gdpr_documentation.md, P3); handling time is used in department aggregates only, never per person or per tester. Logged fields beyond works agreement section 5 are an open gap (compliance/eu_ai_act_compliance.md, Annex A3). One-page "How to review an AI draft" guide (to do, feedback/round1_decision.md) |
| Team leads | Hard and critical cases reach them | A team view that ranks people | Below 0.55 the guide says "Ask your team lead before you act"; UC3 is pitched only (planned: team level, minimum group of 5 agents, works council first) |
| Business leads | Know why customers are unhappy, per department | AI text they cannot check | UC2 figures are counted in code; AI writes only the summary and recommendations; business leads decide what to act on; the Business review tab has one shared demo password (D7); Notion page access to be restricted before real use |
| Works council | No performance monitoring | Logs used to assess agents | Department level only; no agent name or ID; no use for appraisal, pay, warnings or dismissal (works agreement draft 0.3, not signed, section 4). Two group rules, both open: D6 suppresses figures below 5 decided emails (deferred to GTM, not in the flow yet); the works agreement draft asks for 5 agents per report, which the flow cannot count because it stores no agent IDs (compliance/eu_ai_act_compliance.md, Annex A3) |
| Data protection officer | Lawful processing of customer and agent data | Customer emails sent to US processors | Synthetic data only today; no DPA signed today (synthetic MVP); DPAs, EU regions and the full DPIA review before real data (compliance/gdpr_documentation.md; D8) |
| IT | A small, safe setup to run | Public URL, keys, failed runs | Env vars (webhook secret, review password) set in the Render dashboard only, no values in git (D7); Errors table in Airtable. Accepted risk while the data is synthetic: no app login, so Email queue and Write or paste are open to anyone with the URL, and the two n8n test forms have no header auth; SSO login and test forms off before real data (D7; compliance/eu_ai_act_compliance.md, Annex A3) |
| Customers | A fast, correct answer | A wrong or invented promise by AI | A person reviews and sends every reply; code checks for banned phrases, placeholders and links (form only, no fact checking); guide links never in a customer reply (compliance/eu_ai_act_compliance.md); customer privacy notice still to write (compliance/gdpr_documentation.md) |

### Users of the system

| User | Role | Sees |
|---|---|---|
| Support agent | Works one email at a time and decides | Email, AI draft, flags, how-to guide; no score about themselves |
| Business lead | Reads the department review in Notion | Department figures only |
| Team lead (UC3, pitched) | Takes the cases the guide hands over | No new view |
| Admin | Uploads the 4 how-to PDFs; reads the Errors table | Raw Airtable rows, per email, not per person |

No agent name or ID is stored (n8n/round2/workflow_documentation.md).

## Success criteria

At least 2 measurable outcomes: first response SLA and CSAT have a baseline with a label; the four workbench metrics are counted from the Airtable log in the pilot. Targets come only from the files; where none exists, the target is to be agreed with Chleo at pilot kickoff.

Per department, never per agent; never for appraisal.

| Metric | Definition | Baseline (label, source) | How measured | Target |
|---|---|---|---|---|
| First response SLA | Share answered within 24 h | median 31 h, 58% within 24 h (synthetic, research/sector_research.md) | Mail timestamps; Airtable created to decided_at | 90% within 24 h (target (proposed), research/sector_research.md); confirm with Chleo at kickoff |
| CSAT | Share of email scores 4-5 | 73.5% (computed proxy, research/sector_research.md); own: to be measured in pilot | Survey after the reply (not in Airtable) | 85% (target (proposed), research/sector_research.md); confirm with Chleo at kickoff |
| Minutes saved per email | Manual minus AI-assisted minutes | 10: 15 manual (estimate) minus 5 with AI (measured, self-reported, one person, learning bias); conservative 2.1 (cost_estimation/cost_analysis.md) | Airtable handling_seconds; timing test (R2-07); R2-07 measured 1 Dec 2026: 5.0 min saved per email (mean, manual 8.8 vs app 3.8 min, 57% less; measured, self-timed, 3 volunteer lay testers, n = 15 runs per mode, synthetic emails; evidence/timing_test.md); department aggregates only, never per person or per tester | to be agreed with Chleo in the pilot kickoff |
| Edit rate | Edited / decided | to be measured in pilot | Airtable status; Notion Edited % | No target: a quality signal on the AI draft, per department, never an agent goal (automation bias; agents may reject freely, works agreement draft, knowledgebase/source/04_works_agreement_ai.md, section 3) |
| Reject rate | Rejected / decided | to be measured in pilot | Airtable status; Notion Rejected % | No target: a quality signal on the AI draft, per department, never an agent goal (automation bias; agents may reject freely, works agreement draft, knowledgebase/source/04_works_agreement_ai.md, section 3) |
| Guide usefulness | Yes / (Yes + No), optional | to be measured in pilot | Airtable guide_useful; Notion Guide useful % | to be agreed with Chleo in the pilot kickoff |

Decided = Approved + Edited + Rejected.

handling_seconds and the per-email timestamps are employee data: shift plans can link a timestamp to a person (compliance/gdpr_documentation.md, P3). They feed department aggregates only.

## Out-of-scope boundaries

**In scope:** UC1 workbench (German and English, 4 departments, one procedure per email); UC2 review in Notion; synthetic emails only; UC3 as a pitch.

**Out of scope:**
- Auto-sending.
- Reading attachments (H4: the draft thanked for photos it never saw).
- Live CRM or order data.
- Agent-level reporting.
- Prompt v6: GTM next sprint (D5).
- Multiple procedures per email (H2: the guide covered only the return).
- Minimum group of 5 in the UC2 flow: deferred to GTM (D6); needed before real agent data, because a small average can point to one person.
- No real customer or agent data until data processing agreements, a DPIA and works council agreement are in place.

**Boundaries set since the first version:**
- Business review: one shared password (env var REVIEW_PASSWORD), demo level; a real login or SSO is not part of the MVP and comes before real use (D7).
- Synthetic data only in the MVP: the public URL and the missing minimum group are acceptable only while the data is synthetic (D6, D7, D8).
- No per-agent reporting of any kind (ranking, speed, quality per person): it would trigger a new EU AI Act assessment and needs the works council first (compliance/eu_ai_act_compliance.md).
- No auto-send: the human decision is what the EU AI Act classification rests on (compliance/eu_ai_act_compliance.md).
- No attachments: the workbench does not read them (H4, evidence/stress_test_results.csv).
- No live order data: the draft makes no claim of dispatch status or check results (prompt v5, langsmith/monitoring_note.md).
- Prompt v6 (example emails per priority level): GTM next sprint; v5 stays frozen (D5).
- UC3: no build before the works council agrees (compliance/eu_ai_act_compliance.md).
- Full DPIA review (DPO advice, works council, sign-off): part of the GTM plan, before real data (D8).
- Two minimum-group rules: 5 decided emails (D6, deferred) and 5 agents per report (works agreement draft, section 4); the flow stores no agent IDs, so the agent count is open (compliance/eu_ai_act_compliance.md, Annex A3).
- Before real data (compliance/gdpr_documentation.md, Annex A2): DPAs and EU regions, DPIA review with DPO advice, privacy notices, works council agreement, 90-day deletion job, names removed by code, SSO login and the n8n test forms deactivated.
- Re-run compliance/eu_ai_act_compliance.md before prompt v6 or any new model, a new use case or user group, any per-agent use, auto-send, real data, or a change in the AI Act (Conformity Assessment Summary, re-assessment triggers).
- Write or paste: synthetic test emails only, no real personal data, no names in notes (compliance/gdpr_documentation.md).

## How this evolved from Round 1

**Industry and core use case: kept.** Spreekorb stays a Berlin e-commerce company with the email customer service focus, and UC1 (AI triage + reply drafts, a person approves) stays the core use case: decision KEEP in feedback/round1_decision.md. We did not change industry or use case after the Round 1 feedback from the teaching staff; the feedback asked for more evidence and a clearer dashboard, not for another use case. What changed after the feedback is in the table.

Based on feedback/round1_feedback.md and feedback/round1_decision.md.

| Round 1 | Round 2 | Why (feedback or result) | File |
|---|---|---|---|
| UC1: AI triage + reply drafts in n8n; a person set Approved, Edited or Rejected; nothing was sent | UC1 agent workbench: email > AI draft > how-to guide; approve, edit by prompt or reject; Gradio on Render + n8n | Result: the method works and is visible; the feedback asks for more evidence, not another use case | feedback/round1_decision.md; decisions/decision_log.md (D3) |
| No how-to guide | Step by step how-to guide from the 4 how-to PDFs (Pinecone + Cohere), with links to the ops tools for the agent only | Round 2 decision: help the agent act on the email, not only reply | feedback/round1_decision.md |
| UC2 root cause report; an analyst checks every cause | UC2 department review one-pager for business leads in Notion | Round 2 decision; feedback idea: use the human edits as a learning loop | feedback/round1_decision.md; decisions/decision_log.md (D3) |
| UC3 team view | Pitched only, not built; works council agreement first | Round 2 decision | feedback/round1_decision.md |
| 20 held-out synthetic emails: queue 85%, priority within one level 95% (measured) | KEEP UC1 as the workbench with a guide | Result: the method works and is visible | feedback/round1_decision.md |
| Clean test set, one topic per email | 8 hard emails: angry, two requests, mixed language, safety | Feedback idea: test the hard emails too | evidence/stress_test_results.csv |
| Timing test by one person who built it | 3 volunteer neighbours (not classmates), with and without the AI draft: 5.0 min saved per email (57%), measured, self-timed (R2-07, done 1 Dec 2026) | Feedback: let 2 to 3 other people time emails with and without the AI draft | evidence/timing_test.md |
| Priority unclear: labels agree on 14 of 20 | Finding documented; prompt v6 to GTM next sprint, v5 frozen | Feedback idea: priority is not clearly defined yet | decisions/decision_log.md (D5) |
| Product Support queue match 0.4 (n=5) | Misroute analysis done (R2-07): S44, S47 (damaged items) went to Returns, S16 is a label question; fix in prompt v6, no change to v5 | Feedback idea: look closely at Product Support | evidence/product_support_analysis.md |
| Human edits as a learning loop | "What agents changed" in UC2 | Feedback idea: learning loop | n8n/round2/workflow_documentation.md |
| Dashboard: M4 differs, M7 missing | M4 retired, M7 trust tile added | Feedback: M4 shows different numbers; M7 is the trust evidence | dashboard/dashboard_documentation.md |
| One real example beats seven charts | Example in the deck (R2-15, to do); one-page guide "How to review an AI draft" done (R2-14, 1 Dec 2026, knowledgebase/09_how_to_review_an_ai_draft.pdf) | Feedback idea; "need training" is the top reason in the synthetic pulse | feedback/round1_decision.md |
| EU AI Act for UC1: likely minimal or limited risk (our assessment) | Assessment per use case: not high-risk while the red lines hold (no per-agent use, no auto-send), treated as limited risk as a precaution; GDPR documentation and a DPIA draft | Round 2 compliance priorities: Pinecone and Cohere are new processors | compliance/eu_ai_act_compliance.md; feedback/round1_decision.md |

## Annex

### A1. Where the first version's sections are now

| First version | Now |
|---|---|
| 1. Problem | Business problem statement (statement + Facts behind the problem) |
| 2. Users | Key stakeholders and interests (Users of the system) |
| 3. Use cases | Proposed AI solution and system type (Use cases) |
| 4. Round 1 to Round 2 evolution | How this evolved from Round 1 (same rows, two new columns) |
| 5. In scope and out of scope | Out-of-scope boundaries |
| 6. Success metrics | Success criteria |
| 7. Human in the loop | Proposed AI solution and system type (Human in the loop) |
