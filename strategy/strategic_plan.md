Plan for an invented company (Spreekorb). Numbers are labelled measured, computed, estimate or synthetic; proposals are marked proposed.

# Strategic deployment and commercialisation plan: Spreekorb Email Workbench (R2-13)

Written by notebooks/R2-13_strategic_plan.ipynb, 1 Dec 2026. Owners are roles (Chleo is the CEO in the case). Team or department level only, minimum group of 5. Not legal advice.

## 1. Phases: POC > Pilot > Full deployment > Scale (optional)

**Done today:** the MVP is live on Render (free plan), synthetic emails only; AI draft and how-to guide, the agent approves, edits or rejects, nothing is sent automatically (app/mvp_documentation.md). Evidence: timing, stress and error tests (evidence/).

| | POC (done) | Pilot | Full deployment | Scale (optional) |
|---|---|---|---|---|
| Goal | Draft and guide work, open to inspection | Time saved and safety with real emails | Standard way to open an email, all 4 departments | More value from the same assets |
| Scope | Round 1 n8n POC + Round 2 MVP, synthetic data | All "before pilot" and "before real data" gates (section 7), then one team of 8 (estimate), real emails, opt-in | Department by department, EU hosting, always-on app | More channels (own works agreement each); UC3 team view only with works council agreement; other DACH e-commerce clients |
| Who | AI consultant, 3 testers | Project lead, Head of CS, one team, DPO, works council, IT owner | Head of CS, IT owner | CEO, Head of CS, AI consultant |
| Duration | Done | 6 weeks preparation + 8 weeks live (NOTE, section 2) | 8 weeks rollout, then run | After the first 6-month review |
| Adds | | Real emails, new models, prompt v6, login, sign-offs | All agents trained | New channels, clients |
| Exit gate | Go decision by Chleo | Greenlight list (section 5) | Results reviewed by management; team-level SLA and CSAT reported; handover done | New use: AI Act assessment and DPIA re-run, works council first |

## 2. Timeline and milestones

NOTE: pilot length differs: 6 weeks (cost_estimation/timeline_estimate.md), 8 weeks one team (works agreement section 7), 2 months one team, then 2 months 50%, then 100% (ROI expected case). The plan follows the ROI model: 8 weeks live pilot = ROI months 1 and 2, 8 weeks rollout = months 3 and 4, full from month 5; the 6 weeks become the preparation (that pilot scope holds the DPA and works council work).

Week 0 = go decision by Chleo. Proposed calendar start: go decision 4 Jan 2027, week 1 from 11 Jan 2027 (proposed).

| # | Milestone | Week | Calendar (proposed) | Owner role | Gate |
|---|---|---|---|---|---|
| M0 | Go decision | 0 | 4 Jan 2027 (proposed) | CEO (Chleo) | POC evidence reviewed |
| M1 | Kickoff: KPI targets, what freed time buys | 1 | 11 Jan 2027 (proposed) | Project lead | Item 23 |
| M2 | Build, compliance, training gates closed | 6 | 19 Feb 2027 (proposed) | Project lead | Items 1 to 5, 7 to 15, 17 to 20, 22 |
| M3 | Pilot live: one team, real emails | 7 | 22 Feb 2027 (proposed) | Head of CS | All earlier gates |
| M4 | Mid-pilot check | 10 | 15 Mar 2027 (proposed) | Project lead | Stop rule |
| M5 | Re-measure time; off-topic tests | 11 to 13 | 22 Mar to 9 Apr 2027 (proposed) | Project lead | Items 6, 16 |
| M6 | Greenlight decision | 14 | 16 Apr 2027 (proposed) | CEO (Chleo) | Section 5 |
| M7 | Rollout by department | 15 to 22 | 19 Apr to 11 Jun 2027 (proposed) | Head of CS, IT owner | Item 21 |
| M8 | Full deployment | 23 | 14 Jun 2027 (proposed) | Head of CS | Rollout exit |
| M9 | First 6-month review | 40 | 11 Oct 2027 (proposed) | Management, works council, DPO | Scale options |
| M10 | Second model migration | ROI month 19 | Aug 2028 (proposed) | IT owner | Item 24 |

```mermaid
gantt
  title Phases and gates (POC done, later dates proposed)
  dateFormat YYYY-MM-DD
  axisFormat %b %y
  section POC
  POC and MVP, synthetic :done, 2026-11-26, 2026-12-02
  Go decision :milestone, 2027-01-04, 0d
  section Pilot
  Preparation, gates :prep, 2027-01-11, 6w
  Pilot live, one team :after prep, 8w
  Greenlight :milestone, 2027-04-16, 0d
  section Full deployment
  Rollout :2027-04-19, 8w
  Full deployment :milestone, 2027-06-14, 0d
  6-month review :milestone, 2027-10-11, 0d
  section Scale
  Scale options :2027-10-11, 12w
```

## 3. Go-to-market

**(a) Internal rollout at Spreekorb.** Buyer: the CEO (Chleo) decides, the Head of customer service owns the result. Channel: one opt-in pilot team, then department by department. "Pricing" = the ROI case (section 6a): break-even in month 10 expected, none within 36 months in the conservative case, so the pilot measures first.

**(b) Consultant offer to other DACH e-commerce companies.** Buyers: Head of customer service or COO at mid-size e-commerce companies with an email backlog; qualifying rule (proposed): at least 929 emails per month, the 36-month break-even volume (strategy/roi_risk_assessment.md). Channel: consultant-led pilots, referrals, n8n and e-commerce communities. Pricing: section 6b.

**Differentiator:** a person decides every reply; a how-to guide with tool links (most of the saving: the AI part is about 40 s, about 18% of the app time, evidence/timing_test.md); works council and GDPR ready (team level, no agent names); EU AI Act documentation; measured evidence; German and English.

**Competitors (categories only, no product claims):** helpdesk AI add-ons, generic chatbots. We differ by approach: no customer-facing bot, guide, compliance pack.

## 4. Stakeholder communication plan

"AI suggests, a person decides" opens every channel.

| Stakeholder | Cares about | Key message | Channel | Frequency | Owner role | Phase |
|---|---|---|---|---|---|---|
| CEO (Chleo) | CSAT; black-box fear | One email > AI draft > what the agent changed | Live demo, KPI page | M0, M4, M6 | Project lead | All |
| Head of customer service | Capacity, SLA | Freed time is capacity, not headcount | Steering | Every 2 weeks (proposed) | Project lead | Pilot, Full |
| Team leads | Hard cases; no ranking | The guide hands critical cases to you | Briefing | Weekly in pilot (proposed) | Head of CS | Pilot, Full |
| Agents | Training; not watched | Training first; reject freely; no per-agent figures | Walkthrough, team guide | Before use, then monthly (proposed) | Team leads | Pilot, Full |
| Works council | No monitoring | Team level, minimum group of 5, no appraisal use | Formal meeting | Before and after pilot, every 6 months | Management | All |
| Data protection officer | Lawful processing | No real data before DPAs, EU regions, DPIA sign-off | DPIA review | Before pilot, every 6 months | Project lead | Pilot |
| Legal counsel | Art. 50(2), registration | Our readings, for your confirmation | Memo | Before pilot and rollout | Project lead | Pilot |
| IT | Safe setup | Login, EU hosting, rate limits, no keys in git | Tickets, handover | Per gate | IT owner | Pilot, Full |
| Business leads | Why customers are unhappy | Figures counted in code, AI writes the summary | Notion review | Weekly (proposed) | Head of CS | Full |
| Customers | Correct answer | A person sends every reply | Privacy notice, reply line | Only if Art. 50 marking or a reply line is decided | Legal counsel | Pilot |

**Answer to "need training"** (top reason in the synthetic team pulse, 24 answers): training before first use (walkthrough of about 15 minutes plus 1.0 h practice, estimates) and the one-page team guide "How to review an AI draft".

## 5. KPIs per phase

Baseline = POC today. Per team, never per agent; below 5 suppressed (D6); never for appraisal. Scale: same KPIs per channel or client.

| KPI | Definition | Source | POC baseline (label) | Pilot target | Full deployment target |
|---|---|---|---|---|---|
| Minutes saved per email | Manual minus app, trained agents, counterbalanced | Re-measure sheet; handling_seconds | 5.0 (measured, lay testers) | At least 1.6 (G1) | To agree with Chleo at pilot kickoff |
| Adoption share | Emails in the workbench / all emails | Airtable rows vs mailbox | 56% (synthetic); 80% expected (estimate) | At least 80% (G2) | At least 80% |
| Approve / edit / reject rate | Share of decided | Airtable status | 60% / 40% / 0% (measured) | No target, never an agent goal | Same |
| Critical escalations missed by the draft | Caught by agent or guide? | ai_reason, spot check | Draft 0 of 2, guide 2 of 2 (measured) | 0 sent unescalated (G3) | 0 |
| Guide useful % | Yes / (Yes + No) | guide_useful | To be measured | To agree with Chleo at pilot kickoff | Same |
| First-response SLA | Answered within 24 h | Mail time stamps | 58% (synthetic) | Tracked | 90% (target, proposed) |
| CSAT | Share of scores 4 to 5 | Survey | 73.5% (computed, proxy) | Tracked | 85% (target, proposed) |
| AI cost per email | AI EUR / emails | Bills, LangSmith | 0.00265 EUR; 0.00687 on successor models (estimate) | At most 0.00687 EUR | Same |
| Error rate | Failed / all runs | Errors table | 9 test failures, 3 HTTP 429 (measured) | To agree with Chleo at pilot kickoff | Same |

**Greenlight pilot > full deployment (proposed):**
- **G1** Minutes saved per email, measured with trained agents (item 16), at or above **1.6 min**: expected-case break-even within 36 months (strategy/roi_risk_assessment.md, Break-even note; 12 months would need 4.1 min).
- **G2** Adoption at or above **80%** of the pilot team's emails: the expected-case share (same file).
- **G3** No critical escalation sent without escalation (items 3, 8).
- **G4** Works agreement signed (item 17) and post-pilot review by management and works council held.
- **G5** DPIA signed off (item 5); no residual risk high (else Art. 36 GDPR consultation first).
- **G6** All items with gate "before rollout" closed (items 6, 21).

**Stop / rework rule (proposed):** G1 or G2 missed: no rollout; rework and re-measure in one extra pilot block of up to 8 weeks; still below 1.6 min or the 56% floor: stop, Chleo decides on opt-in use. G3 fails: pause the pilot that day, fix, re-run the stress set. G4 or G5 open: no rollout.

## 6. Commercialisation model

**(a) Spreekorb: internal tool.** Expected case, copied from strategy/roi_risk_assessment.md:

| Item | Expected case | Label |
|---|---|---|
| Upfront (build, compliance, training, first migration) | 27,939 EUR | computed from estimates |
| Ongoing cost per month | 548.53 EUR | computed |
| Value per month after ramp-up | 4,630 EUR | estimate |
| ROI 12 / 36 months; break-even | 24.1% / 212.9%; month 10 | computed |
| Conservative case | ROI 36 months -3.0% | computed |

**(b) Consultant offer (proposed),** from the ROI cost lines (build already at the consultant day rate):

| Component | Logic | Price (proposed) |
|---|---|---|
| Fixed-price pilot | Pilot build 11,400 + compliance work 4,370 + first migration 2,280 EUR (estimates); training inside the build days | 18,050 EUR (proposed) |
| Rollout | Rollout build 7,600 EUR, or per department 7,600 / 4 | 7,600 EUR or 1,900 EUR per department (proposed) |
| Managed service | Running costs 548.53 EUR per month + 30% margin (proposed) | 713.09 EUR per month (proposed) |

Payback in view (proposed): the fee is about 15% of the expected value of 4,630 EUR per month; the client keeps about 3,917 EUR per month. Agent training time (2,289 EUR, estimate) stays a client cost.

**Reusable assets:** n8n workflows, how-to PDF template, prompt and evaluation set, compliance templates, team guide.

## 7. Carried items and gates

Items 1 to 9: spec (D9); 10 onward found later. Pilot prep = weeks 1 to 6.

| # | Item | Phase | Owner role | Gate it blocks | Source |
|---|---|---|---|---|---|
| 1 | Login for all tabs: extend the Business review login (shared password, R2-06) to Email queue and Write or paste (Gradio auth or SSO) | Pilot prep | IT owner | Before any real use (pilot) | D7, D9; app/mvp_documentation.md |
| 2 | Art. 50(2) marking plan for the reply drafts: OpenAI watermark question, verbatim draft log, 200-token decision, counsel confirms | Pilot prep | Legal counsel; CEO decides the reply line | Before the pilot goes live | D9; compliance/eu_ai_act_compliance.md (Art. 50 transparency) |
| 3 | Prompt v6 sprint: priority wording; escalation of safety and legal cases (H6, H7); Product Support routing (examples from the tuning set only); saved-reply risks (12-hour promise, PayPal-only refund timing, care advice, missing sign-off); dev run, then one held-out run | Pilot prep | AI consultant | Before the pilot | D5; evidence/stress_test.md, evidence/product_support_analysis.md, evidence/timing_test.md |
| 4 | Minimum group of 5 in the n8n flow (department review) | Pilot prep | AI consultant | Before real agent data | D6 |
| 5 | Full DPIA review: DPO advice, ratings, works council, sign-off | Pilot prep | DPO; management signs | Before real data | D8; compliance/dpia_draft.md |
| 6 | Threshold 0.55: test more off-topic emails (tuning set only) | Pilot | AI consultant | Before rollout | evidence/stress_test.md |
| 7 | Training before use (Art. 4), with the team guide | Pilot prep; each department before rollout | Team leads | Before the pilot | compliance/eu_ai_act_compliance.md (Annex A2) |
| 8 | Department review shows Escalations 0 next to legal and data protection reasons: fix and re-test | Pilot prep | AI consultant | Before real use | board.md, R2-05 note |
| 9 | Confirm the n8n region; employee-data legal basis with the DPO | Pilot prep | IT owner; DPO | Before real data | compliance/gdpr_documentation.md |
| 10 | Successor models (GPT-5.4 mini with EU processing, cohere-rerank-4-fast), re-evaluation, threshold re-tune | Pilot prep | AI consultant | Before the pilot | strategy/roi_risk_assessment.md (R4) |
| 11 | Cohere production key, retry with backoff on the Cohere node, rate and spend limits | Pilot prep | IT owner | Before the pilot | evidence/error_test.md (HTTP 429) |
| 12 | DPAs with all processors and EU regions (Render, n8n, OpenAI, Airtable, Notion, Pinecone, Cohere) | Pilot prep | DPO, IT owner | Before real data | compliance/gdpr_documentation.md |
| 13 | Deletion job for the agreed retention; delete the timing-test rows (tester promise) | Pilot prep | AI consultant | Before real data | compliance/gdpr_documentation.md; evidence/tester_briefing_privacy.md |
| 14 | Deactivate the two n8n test forms (no header auth) | Pilot prep | IT owner | Before real use | n8n/round2/workflow_documentation.md |
| 15 | Render on a paid always-on instance in an EU region | Pilot prep | IT owner | Before real use | app/mvp_documentation.md |
| 16 | Re-measure time per email with trained agents, counterbalanced | Pilot | Project lead | G1, before rollout | evidence/timing_test.md (Limits) |
| 17 | Works agreement: logged fields beyond section 5, group rule (5 agents vs 5 emails), signature | Pilot prep | Management, works council | Before the pilot; G4 | compliance/eu_ai_act_compliance.md (Annex A3) |
| 18 | Names removed by code before storing and before the review LLM call; search query cut | Pilot prep | AI consultant | Before real data | compliance/gdpr_documentation.md (A2) |
| 19 | Privacy notice, agent information, basis for error logging (P5), restriction marker | Pilot prep | DPO | Before real data | compliance/gdpr_documentation.md (A2) |
| 20 | Notion pages for business leads only; percent scale (0 to 100 vs fraction) | Pilot prep | IT owner | Before real use | strategy/use_case_definition.md; board.md (R2-05) |
| 21 | Legal check: registration duty and Annex IV outline | Pilot | Legal counsel | Before rollout | compliance/eu_ai_act_compliance.md (Annex A3) |
| 22 | App-level error tests: timeout, wrong URL, workflow offline | Pilot prep | IT owner | Before the pilot | evidence/error_test.md |
| 23 | Decide what the freed time buys | Pilot prep | Head of CS | Before the pilot | strategy/roi_risk_assessment.md (R7) |
| 24 | Second model migration (month 19, estimate), same re-evaluation | Full deployment | IT owner | Before the change goes live | strategy/roi_risk_assessment.md |
| 25 | Tableau Cloud licence if real data is shown | Full deployment | IT owner | Before real data on a dashboard | cost_estimation/timeline_estimate.md |

**Checked, already covered:** S16 labelling rule (item 3); EU tiers, Zero Data Retention (item 12); spending limit (item 11); n8n hosting (items 9, 12); DSK list, customer views (item 5); reply line (item 2); demo, screenshots, deck example (card R2-15); learning loop (done in UC2); 6-month reviews (M9).
