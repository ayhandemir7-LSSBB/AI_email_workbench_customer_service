# Use case definition: Spreekorb email customer service (R2-01)

Spreekorb is an invented company: Berlin e-commerce, about 500 people, no AI yet. All emails used so far are synthetic. Labels: computed (Shopzilla, public proxy data of another company), synthetic, measured, estimate, target (proposed).

## 1. Problem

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

## 2. Users

| User | Role | Sees |
|---|---|---|
| Support agent | Works one email at a time and decides | Email, AI draft, flags, how-to guide; no score about themselves |
| Business lead | Reads the department review in Notion | Department figures only |
| Team lead (UC3, pitched) | Takes the cases the guide hands over | No new view |
| Admin | Uploads the 4 how-to PDFs; reads the Errors table | Raw Airtable rows, per email, not per person |

No agent name or ID is stored (n8n/round2/workflow_documentation.md).

## 3. Use cases

| Use case | AI does | Human decides | Round 2 status |
|---|---|---|---|
| UC1 Agent workbench | Email > AI draft (prompt v5) with queue, priority and flags > how-to guide from the department PDF (Pinecone + Cohere, threshold 0.55) | Agent: Approve, Edit by prompt (tone only) or Reject | Built |
| UC2 Department review | Figures counted in code; AI writes summary, "What agents changed" and 3 recommendations from aggregates | Business leads decide what to act on | Built (Notion, department or All, business leads only) |
| UC3 Team view | CSAT, response time and AI adoption intent per team, minimum group of 5 | Team leads, only after works council agreement | Pitched only; needs works council agreement first |

Source: decisions/decision_log.md (D3).

## 4. Round 1 to Round 2 evolution

Based on feedback/round1_feedback.md and feedback/round1_decision.md.

| Round 1 result or feedback point | What changed in Round 2 | Where it lives |
|---|---|---|
| 20 held-out synthetic emails: queue 85%, priority within one level 95% (measured) | KEEP UC1 as the workbench with a guide | feedback/round1_decision.md |
| Clean test set, one topic per email | 8 hard emails: angry, two requests, mixed language, safety | evidence/stress_test_results.csv |
| Timing test by one person who built it | 2 to 3 classmates, with and without the AI draft (R2-07, to do) | specs/R2-07_evidence.md |
| Priority unclear: labels agree on 14 of 20 | Finding documented; prompt v6 to GTM next sprint, v5 frozen | decisions/decision_log.md (D5) |
| Product Support queue match 0.4 (n=5) | Misroute analysis (R2-07, to do) | specs/R2-07_evidence.md |
| Human edits as a learning loop | "What agents changed" in UC2 | n8n/round2/workflow_documentation.md |
| Dashboard: M4 differs, M7 missing | M4 retired, M7 trust tile added | dashboard/dashboard_documentation.md |
| One real example beats seven charts | Example in the deck; one-page guide "How to review an AI draft" (to do) | feedback/round1_decision.md |

## 5. In scope and out of scope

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

## 6. Success metrics

Per department, never per agent; never for appraisal.

| Metric | Definition | Baseline (label, source) | How measured | Target |
|---|---|---|---|---|
| First response SLA | Share answered within 24 h | median 31 h, 58% within 24 h (synthetic, research/sector_research.md) | Mail timestamps; Airtable created to decided_at | 90% within 24 h (target (proposed), research/sector_research.md); confirm with Chleo at kickoff |
| CSAT | Share of email scores 4-5 | 73.5% (computed proxy, research/sector_research.md); own: to be measured in pilot | Survey after the reply (not in Airtable) | 85% (target (proposed), research/sector_research.md); confirm with Chleo at kickoff |
| Minutes saved per email | Manual minus AI-assisted minutes | 10: 15 manual (estimate) minus 5 with AI (measured, self-reported, one person, learning bias); conservative 2.1 (cost_estimation/cost_analysis.md) | Airtable handling_seconds; timing test (R2-07) | to be agreed with Chleo in the pilot kickoff |
| Edit rate | Edited / decided | to be measured in pilot | Airtable status; Notion Edited % | to be agreed with Chleo in the pilot kickoff |
| Reject rate | Rejected / decided | to be measured in pilot | Airtable status; Notion Rejected % | to be agreed with Chleo in the pilot kickoff |
| Guide usefulness | Yes / (Yes + No), optional | to be measured in pilot | Airtable guide_useful; Notion Guide useful % | to be agreed with Chleo in the pilot kickoff |

Decided = Approved + Edited + Rejected.

## 7. Human in the loop

- **Nothing is sent automatically.** Drafts are labelled "AI draft, a person decides."
- **Every draft is approved, edited or rejected by a person.** Edit by prompt never adds a promise, amount or fact.
- **Guide links are for agents only**, never in a customer reply; code keeps only links from the retrieved procedure.
- **Code checks are shown as flags**, never fixed silently. Below 0.55: "No matching procedure. Ask your team lead before you act."
- **Critical cases escalate.** In the stress test the v5 draft missed both critical escalations, H6 (safety) and H7 (legal); the guide caught both (PS-06, CS-07; evidence/stress_test_results.csv).
- **Scores rate the AI drafts, never agents** (langsmith/monitoring_note.md). Prepared for works council review; no compliance claim.
