Our assessment for an invented company (Spreekorb). Not legal advice; to be confirmed by Spreekorb's legal counsel before rollout.

# EU AI Act assessment: Spreekorb Email Workbench (R2-11)

Scope: UC1 and UC2 as built, UC3 as pitched (strategy/use_case_definition.md). Synthetic data only today. No claim of compliance.

Structure: the four top-level sections follow the official deliverable list (EU AI Act Compliance Documentation). Content from the first version that fits no deliverable item is in the Annex. Old section numbers: see Annex A4.

## Risk classification + step-by-step reasoning

### Legal basis used

| Legal fact | Applies | Source |
|---|---|---|
| The AI Act is Regulation (EU) 2024/1689, amended by the Digital Omnibus on AI (in force July 2026) | Amendment since July 2026 | EUR-Lex: https://eur-lex.europa.eu/eli/reg/2024/1689/oj |
| Annex III high-risk obligations (incl. employment) apply from 2 December 2027, not 2 August 2026 | From 2 December 2027 | Orrick, Jul 2026: https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes |
| Art. 50 transparency obligations apply | Since 2 August 2026 | Goodwin, Aug 2026: https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force |
| Art. 50(2): providers of AI systems generating text mark the outputs in a machine-readable format and make them detectable as AI-generated, as far as technically feasible; not where the system only does standard editing or does not substantially alter the input | Since 2 August 2026 | Art. 50 text (mirror of the Official Journal; EUR-Lex not opened): https://artificialintelligenceact.eu/article/50/ |
| Commission guidelines on Art. 50, C(2026) 7702 final, 5 Nov 2026: an organisation that builds an AI system in-house and uses it under its own name is a provider (point 11); testing before putting into service is excluded, real-world testing is not (point 22); content mixed with human-made material still counts as AI-generated (point 59); rewriting beyond grammar needs marking (points 90 to 92); narrow internal exception with 3 conditions (point 87); transition to 2 Dec 2026 only for systems put into service before 2 Aug 2026 (point 153) | Guidance, not binding | European Commission (PDF read 1 Dec 2026): https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems |
| Code of Practice on Transparency of AI-generated Content, final, 10 June 2026, voluntary: for free-form text one marking layer (an imperceptible watermark) is enough; very short text (below about 200 tokens) is exempt; logging is an optional extra, not enough alone (Sub-measures 1.1.2, 1.1.3) | Voluntary reference for Art. 50(2) | European Commission: https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content; FAQ: https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content |
| Art. 4 AI literacy: providers and deployers take measures to support sufficient AI literacy, not ensure a level per person | Since 2 February 2025 | White & Case: https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act |
| Registration information simplified for self-assessed non-high-risk systems under Art. 6(3): the duty to register remains, the Annex VIII information is simplified, and providers must document the Art. 6(3) assessment before placing the system on the market | Since 27 July 2026 (Omnibus in force) | Lewis Silkin, 27 Jul 2026: https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo |

Works council rules come from the Spreekorb works agreement draft (knowledgebase/source/04_works_agreement_ai.md), not from the AI Act.

The Art. 5, Annex I, Annex III, Art. 6(3), Art. 6(4), Art. 9 to 15, Art. 26 and Art. 50 readings below, and what we say about CE marking and the declaration of conformity, are our reading of the Regulation, not a cited source; to be confirmed by counsel. The EUR-Lex text could not be opened on 1 Dec 2026 (empty page), so no article is quoted word for word here.

### Step by step per use case

**UC1 Agent workbench** (email > AI draft > how-to guide; approve, edit by prompt, reject)

1. **AI system?** Yes. gpt-4o-mini infers a queue, a priority, a reason and a draft reply from the email text, and writes the how-to guide from retrieved procedures (n8n/round2/workflow_documentation.md).
2. **Art. 5 prohibited practice?** No. It does not manipulate, exploit vulnerabilities, score people socially or recognise emotions; it drafts text for a person who decides.
3. **Annex I product?** No. The workbench is office software, not a product or a safety component of a product under the Annex I legislation.
4. **Annex III area?** No. Answering customer emails is not one of the Annex III areas. Point 4 (employment) is not touched: the logs hold no agent name or ID and are not used to assess agents (works agreement section 4).
5. **Art. 6(3) exception check:** not needed, because step 4 finds no Annex III area.
6. **Art. 50 transparency:** customers do not interact with the AI directly; they get a reply that an agent reviewed and sent as their own text. Agents see the label "AI draft, a person decides." Art. 50(2) machine-readable marking applies to the AI-drafted reply text once the workbench is put into service (pilot with real emails); today's synthetic tests fall under the testing exclusion (our reading of the Commission guidelines, for counsel; details: Mandatory requirements summary, Art. 50 transparency).
7. **Result (our assessment):** not high-risk. Limited risk: Art. 50 transparency applies, with Art. 50(2) marking of the reply drafts from the pilot on (our reading, for counsel).

**UC2 Department review** (KPIs counted in code; AI writes summary, themes and 3 recommendations from aggregates and agent notes)

1. **AI system?** Yes. gpt-4o-mini writes the summary, the themes and the recommendations (Write Insights node).
2. **Art. 5 prohibited practice?** No.
3. **Annex I product?** No.
4. **Annex III area?** Point 4 (employment) is the area to check, because the input comes from agents' work (decisions, edits, handling time). Our reading: point 4 covers AI used to make decisions about workers or to monitor and evaluate their performance and behaviour. Our use stays outside it: figures per department only, no agent name or ID stored, business leads read it, and the works agreement (section 4) bans per-agent statistics and any use for appraisal, pay, warnings or dismissal. Not yet in place: the minimum group of 5 in the flow (D6); see Annex A3.
5. **Art. 6(3) exception check:** not needed on our reading of step 4. If counsel reads UC2 as inside point 4, Spreekorb would need the Art. 6(3) self-assessment, document it before use and register the system (the duty remains; the Annex VIII information is simplified; Lewis Silkin, see Legal basis). Any profiling of individual agents would rule the exception out (our reading of Art. 6(3)).
6. **Art. 50 transparency:** the review page says the recommendations are AI-written and a person decides. Business leads read it; it is not sent to customers.
7. **Result (our assessment):** not high-risk while the red line holds (no per-agent use). Transparency label kept.

**UC3 Team view** (pitched only; CSAT, response time and AI adoption intent per team)

1. **AI system?** Only if AI writes text or scores for it; as pitched it reuses the UC2 approach.
2. **Art. 5 prohibited practice?** No, as long as no emotion recognition at work and no per-person scoring is added.
3. **Annex I product?** No.
4. **Annex III area?** Point 4 is the area to check, closer than UC2 because team leads read it. Our use stays outside only with team level only, minimum group of 5 agents (works agreement section 4) and works council agreement before any build.
5. **Art. 6(3) exception check:** same as UC2; required if counsel reads UC3 as inside point 4.
6. **Art. 50 transparency:** same label as UC2.
7. **Result (our assessment):** not high-risk only while the red line holds; no build before the works council agrees.

### Classification (our assessment, not legal advice)

| Use case | What AI does | Who is affected | Risk class (our assessment) | Why | Red line |
|---|---|---|---|---|---|
| UC1 Agent workbench | Drafts a reply and a how-to guide; the agent approves, edits or rejects; nothing is sent automatically | Support agents (users); customers (get the agent's reply) | Not prohibited (Art. 5); not Annex III; transparency see Mandatory requirements summary | A drafting aid for a person who decides. Customers do not interact with the AI directly; agents know (app label "AI draft, a person decides") | Auto-send; any use of the logs to assess agents |
| UC2 Department review | Counts KPIs in code; AI writes a summary, themes and 3 recommendations from aggregates and agent notes | Business leads (readers); agents as a group | Not Annex III point 4 (employment) | Aggregates per department, minimum group of 5 decided emails (planned, D6), business leads only. Not used to evaluate individual workers | Any per-agent use (ranking, appraisal, monitoring) moves it toward Annex III point 4 and needs works council consent (BetrVG section 87(1) no. 6, 04_works_agreement_ai.md) |
| UC3 Team view (pitched only) | CSAT, response time and AI adoption intent per team | Team leads; agents as a team | Same as UC2, only while the red line holds | Team level only, never per person | Same red line, stronger: team level only, minimum group of 5 agents (works agreement section 4), works council agreement first, no build before it |

Note on UC2: the minimum group of 5 decided emails is not yet in the n8n flow (decision D6, deferred to GTM). Acceptable only while the data is synthetic; it must be in the flow before real agent data is used. The works agreement draft (section 4) asks for 5 agents; the flow stores no agent IDs, so it cannot count agents (gap in Annex A3).

## Mandatory requirements summary

Our assessment finds no high-risk use case, so the high-risk duties do not apply. What applies is Art. 4 and, as a precaution, Art. 50. Where we already do what a high-risk duty asks, it is listed as voluntary good practice.

| Obligation | Applies to us? | Why (our assessment) | How we meet it |
|---|---|---|---|
| Art. 4 AI literacy | Yes | Spreekorb is provider and deployer (Annex A1); applies since 2 Feb 2025 (White & Case) | Team guide R2-14 done (knowledgebase/09_how_to_review_an_ai_draft.pdf, 1 Dec 2026); training before use (works agreement section 6) planned, not done (Annex A2, A3) |
| Art. 5 prohibited practices | No | None of the use cases does a listed practice (step 2) | Red lines in the classification table |
| Art. 50 transparency | Yes | Customers do not interact with the AI directly; Art. 50(2) marking of the AI-drafted reply text applies from the pilot on (our reading of the Commission guidelines, for counsel) | App label on every draft, review page label, optional reply line; marking plan for the pilot in the GTM plan (section Art. 50 transparency below) |
| Art. 6(4) documentation of the Art. 6(3) assessment, and registration | Documentation: voluntary now. Registration: open point for counsel | Lewis Silkin: providers document their Art. 6(3) assessment before placing on the market, and registration remains. Both apply only if a use case counts as Annex III (the article number 6(4) is our reading). Our reading: UC1 is outside Annex III, UC2 and UC3 outside point 4 | This file is the documented assessment (Risk classification). Exact registration duty: open point for legal counsel |
| Art. 9 risk management | No, voluntary | Not high-risk | Gaps table (Annex A3) and DPIA risk register (compliance/dpia_draft.md) |
| Art. 10 data and data governance | No, voluntary | Not high-risk | Synthetic test sets with a tuning and held-out split (data/README.md, langsmith/monitoring_note.md) |
| Art. 11 technical documentation | No, voluntary | Not high-risk | Technical Documentation Outline below |
| Art. 12 record-keeping (logs) | No, voluntary | Not high-risk | Logging section below |
| Art. 13 transparency and instructions for use | No, voluntary | Not high-risk | n8n/round2/workflow_documentation.md, app/mvp_documentation.md; team guide R2-14 (knowledgebase/09_how_to_review_an_ai_draft.pdf, done 1 Dec 2026) |
| Art. 14 human oversight | No, voluntary | Not high-risk | Human oversight section below: a person decides every email |
| Art. 15 accuracy, robustness, cybersecurity | No, voluntary | Not high-risk | Code checks, threshold 0.55, stress test, error handler (error tests 1 Dec 2026: 9 of 9 failures logged with a reference code, evidence/error_test.md), header auth; login on Business review only, all tabs in the GTM plan (Annex A3) |
| Art. 26 deployer duties for high-risk systems | No, voluntary | Not high-risk | Planned: training before use (Annex A2), logs 90 days proposed (voluntary; a high-risk duty would ask for longer, our reading), works council informed in the draft only (works agreement section 4) |

### Art. 50 transparency

Art. 50 transparency obligations apply since 2 August 2026 (Goodwin, see Legal basis).

| Who | What they see today | Source |
|---|---|---|
| Customers | No direct contact with the AI. They get a reply that an agent reviewed, edited if needed, and sent as their own text | n8n/round2/workflow_documentation.md |
| Support agents | The app header, above every tab, says "AI draft, a person decides. Nothing is sent automatically." | app/app.py |
| Business leads | The review page says the recommendations are AI-written and a person decides | n8n/round2/workflow_documentation.md |

**Art. 50(2) legal check: research answer** (1 Dec 2026; our reading of the Commission guidelines and the Code of Practice, see Legal basis; to be confirmed by counsel before the pilot)

| Question | Answer | Source |
|---|---|---|
| Is Spreekorb a provider under Art. 50(2)? | Yes. An organisation that builds an AI system in-house and puts it into service for its own use under its own name is a provider. Building on OpenAI's model does not change that: Spreekorb may rely on a compliant marking by the model provider, but stays responsible. | Guidelines points 11, 74 |
| Are the reply drafts in scope? | Yes. The workbench writes new reply text, and rewrites it on an edit prompt; that is more than standard editing. A human review or edit does not take it out: content mixed with human-made material still counts as AI-generated. | Guidelines points 59, 90 to 92 |
| From when? | Art. 50 applies since 2 Aug 2026. The transition to 2 Dec 2026 covers only systems put into service before 2 Aug 2026. Today's POC and MVP run on synthetic test emails: testing before putting into service, which is excluded. The pilot with real emails is real use or real-world testing, which is not excluded: marking is needed from the first pilot day, with no grace period. | Guidelines points 22, 153 |
| How is text marked? | The Code asks for one layer for free-form text, an imperceptible watermark, because plain text cannot carry metadata. Text below about 200 tokens counts as very short and is exempt; above 200 tokens the watermark applies. Logging the generated text is an optional extra, not enough alone. | Code of Practice, Sub-measures 1.1.2, 1.1.3 |
| What does that mean for our drafts? | The 16 drafts of the timing test had 40 to 82 words (median 65.5; evidence/timing_test_airtable_export.csv): about 52 to 164 tokens at 1.3 to 2 tokens per word (estimate), below 200. Prompt v5 allows up to 120 words (about 156 to 240 tokens, estimate), so the longest drafts can pass 200 tokens. | Computed; Code |
| Internal outputs (how-to guide, department review)? | Possibly exempt under a narrow internal exception: strictly technical output, seen only by a limited number of staff, not shared outside, with safeguards such as role-based access. The guide fits the first three conditions; the safeguard needs the login for all tabs (GTM plan). | Guidelines point 87 |
| Art. 50(4) and Art. 50(1)? | Art. 50(4) covers text published to inform the public on matters of public interest; a private customer reply is not that. Art. 50(1) covers AI systems that interact directly with people; customers get a reply that a person sent, so it is not triggered for them. | Art. 50 text; guidelines |

**Marking plan for the pilot** (part of the GTM plan, specs/R2-13_strategic_plan.md, decision D9):
1. Ask OpenAI whether gpt-4o-mini text output from the API carries a watermark and a detector (not verified here). If it does and it meets Art. 50(2), rely on it.
2. Keep the verbatim log of every AI draft (Airtable already stores the draft) as the extra logging layer, with the proposed 90-day retention (compliance/gdpr_documentation.md).
3. Decide the length question with counsel: keep drafts below about 200 tokens (very short text), or add a watermark for longer drafts.
4. Login for all tabs, also as the safeguard for the internal exception (guide, review page).
5. Counsel confirms this reading before the pilot goes live.

**Our choice anyway** (whatever the legal answer):
- An optional line in the reply template saying that AI assisted the reply. Decision for Chleo; Legal words it, because the Reply Guardrails (03_reply_guardrails.md, section 2) ban "as an AI" phrasing.
- The label in the app stays on every draft.
- The team guide (R2-14) tells agents that they send the reply and are responsible for it.

### Human oversight (voluntary good practice, Art. 14 style)

| Control | How it works | Where |
|---|---|---|
| Approve / edit / reject per email | The agent decides every email. Edit by prompt changes tone and wording only; a request for a promise, amount, guarantee or new fact is not applied | /rewrite and /save webhooks |
| Nothing sent automatically | The workbench has no send step; a reply leaves Spreekorb only as the agent's own text | app label, workflow_documentation.md |
| Code checks shown as flags | Banned phrases, placeholders, length (also sign-off, em dash); shown to the agent, never fixed silently | Draft Checks, Rewrite Checks |
| Links only from the retrieved procedure | Link allowlist in code; internal ops links only in the guide for the agent, never in a customer reply | Check Links |
| No match below 0.55 | Below the rerank threshold 0.55 the guide says "No matching procedure" and shows no links | Pick Procedure (threshold provisional, n = 12) |
| Critical cases: the guide flags them | The guide names the hand-over (PS-06: team lead now; CS-07: legal team, holding reply only). The agent must read it: the v5 draft does not escalate reliably (known limit below) | how-to procedures |

**Known limit (stress test, evidence/stress_test_results.csv):** in H6 (safety) and H7 (legal + status) the prompt v5 draft did not escalate. H6 gave safety advice and a refund hint; H7 promised an update by Friday. The guide picked PS-06 (0.675) and CS-07 (0.635) and caught both. This is why the human stays in the loop: the guide is a second safety net and the agent decides. The draft fix is prompt v6 (GTM next sprint, decision D5); v5 stays frozen. With 8 hard emails this shows a risk, not a rate.

### Logging (voluntary good practice, Art. 12 style)

| What | Where | Content |
|---|---|---|
| Per email | Airtable Review queue | model (model and prompt version: gpt-4o-mini, prompt v5), quality_flags, guide_sources, guide_score, status, decided_at, edit_prompts; also edit_count and timing per email (locked_at, handling_seconds) |
| Per run | n8n executions | Each workflow run; admin only |
| Per failure | Airtable Errors table | execution_id, node, error message cut to 300 characters, reference code; admin only |

- **No agent names or IDs.** No field stores who handled an email. Free-text fields (edit_prompts, reviewer_note) must hold no names; this is a rule, not a technical block, so the admin spot-checks them.
- **Use:** aggregated department reporting only. Never ranking, appraisal or monitoring of individual agents (works agreement section 4).
- **Works agreement:** section 5 lists queue, priority, draft, final reply, status and time stamps. edit_prompts, edit_count, handling_seconds, reviewer_note and guide_score go beyond it (gap in Annex A3).
- **Retention:** 90 days in the works agreement draft (section 5); the final period, also for n8n executions, is set in R2-12 with the data protection officer and the works council.

## Conformity Assessment Summary

**What the law asks.** A formal conformity assessment, CE marking and an EU declaration of conformity are required only for high-risk AI systems (our reading of Regulation (EU) 2024/1689; EUR-Lex could not be opened on 1 Dec 2026, counsel confirms). Our assessment finds no high-risk use case (Risk classification, step 7 per use case), so they do not apply. Nothing here is a CE marking or a declaration of conformity.

**What we do instead.**

| Item | What | Where |
|---|---|---|
| Documented self-assessment | Classification per use case in 7 steps, obligations table, gaps | This file |
| Data protection side | Processors, data flow, register, short DPIA, rights | compliance/gdpr_documentation.md, compliance/dpia_draft.md |
| Owner | Spreekorb management as provider and deployer; counsel confirms | Annex A1 |
| Status | Draft for a synthetic MVP; counsel review open | Line 1 of this file |

**Internal checks we ran** (synthetic data; labels as in the source files)

| Check | What it showed | Evidence | Status |
|---|---|---|---|
| Held-out test (Round 1, prompt v5) | 20 held-out synthetic emails: queue 85%, priority within one level 95% (measured) | langsmith/monitoring_note.md, strategy/use_case_definition.md | Done |
| Smoke test (Workbench) | 4 test emails (T1 to T4; T1b is a re-run): AI queue and guide procedure right in all 4 (measured) | evidence/workbench_smoke_test.csv | Done |
| Stress test (8 hard emails) | AI queue right in 6 of 8; v5 draft missed 2 critical escalations (H6, H7), the guide caught both | evidence/hard_emails.csv, evidence/stress_test_results.csv | Done; fix in prompt v6 (D5) |
| Threshold calibration | 0.55 separates the off-topic case (0.503) from the lowest correct match (0.615); n = 12, provisional | n8n/round2/workflow_documentation.md; evidence/stress_test.md | Done; re-checked on 16 held-out app runs (R2-07): lowest correct 0.689, no false no-match; still provisional (one off-topic case) |
| Render smoke test | Email queue, Write or paste and Business review worked end to end | app/mvp_documentation.md (30 Nov 2026) | Done |
| Timing test (3 volunteer lay testers, with and without the AI draft) | manual 8.8 vs app 3.8 min per email (mean, n = 15 runs per mode): 5.0 min saved per email (57%) (measured, self-timed, synthetic emails) | evidence/timing_test.md, evidence/timing_test.csv, evidence/tester_briefing_privacy.md | Done (1 Dec 2026); test evidence only, below the group of 5 (D6) |
| Code checks on every draft and rewrite | Length, sign-off, em dash, banned phrases, placeholders; link allowlist | Draft Checks, Rewrite Checks, Check Links (n8n) | In place |
| Human approval | A person approves, edits or rejects every email; nothing is sent automatically | Human oversight section | In place |

**Conditions that trigger a re-assessment** (re-run this file before the change; works council first where agents are affected, works agreement section 7)

| Trigger | Why |
|---|---|
| Per-agent reporting of any kind (ranking, speed, quality per person) | Moves UC2 or UC3 toward Annex III point 4 |
| Auto-send of any reply | Removes the human decision that the classification rests on |
| A new use case or a new user group | New purpose, new classification |
| A new model or prompt version (e.g. prompt v6) | Behaviour and test results change |
| Real customer or agent data | GDPR measures and the minimum group of 5 must be in place first |
| A change in the AI Act or new guidance | The readings above may change |

**Registration note.** The Digital Omnibus relaxed registration for self-assessed non-high-risk systems under Art. 6(3): registration remains, with simplified Annex VIII information, and the Art. 6(3) assessment must be documented before placing on the market (Lewis Silkin, see Legal basis). On our reading no use case falls within Annex III (UC2 and UC3 stay outside point 4, counsel confirms), so Art. 6(3) would not be used. **Open point for legal counsel:** the exact registration duty for UC2 and UC3.

## Technical Documentation Outline

Voluntary: technical documentation under Art. 11 is a duty for high-risk systems only (our reading of Regulation (EU) 2024/1689; EUR-Lex could not be opened on 1 Dec 2026, counsel confirms), and none is high-risk in our assessment. We keep this outline as good practice and as a ready start if a use case changes class.

The Annex IV text of Regulation (EU) 2024/1689 could not be opened from EUR-Lex (https://eur-lex.europa.eu/eli/reg/2024/1689/oj) on 1 Dec 2026. The headings below are plain generic headings, not the Annex IV wording; align them with Annex IV before any formal use.

1. **General description and intended purpose:** strategy/use_case_definition.md; app/mvp_documentation.md
   1.1 Provider, deployer and version: Annex A1; model and prompt version in the Airtable field model (gpt-4o-mini, prompt v5)
   1.2 User interface and instructions for use: app/app.py, app/mvp_documentation.md; team guide R2-14 (knowledgebase/09_how_to_review_an_ai_draft.pdf, done 1 Dec 2026)
2. **System design and architecture:** n8n/round2/workflow_documentation.md; n8n/round2/spreekorb_email_workbench.json
   2.1 Prompt and knowledge base: n8n/triage_prompt.md (prompt v5, frozen); knowledgebase/kb_compiled.md
   2.2 Retrieval (how-to guide): knowledgebase/howto_index.csv; workflow_documentation.md, How-to upload and Pick Procedure threshold
   2.3 Data flow and third parties: compliance/gdpr_documentation.md, Data flow map
3. **Data and test sets:** data/README.md; data/processed/spreekorb_emails_60.csv (synthetic, tuning and held-out split); langsmith/heldout_labels_v2.csv
4. **Testing, validation and performance metrics:** langsmith/monitoring_note.md; langsmith/trace_summary.csv; evidence/workbench_smoke_test.csv; evidence/stress_test_results.csv; strategy/use_case_definition.md section 6; evidence/timing_test.md, evidence/stress_test.md and evidence/product_support_analysis.md (R2-07, 1 Dec 2026)
5. **Human oversight:** this file, Mandatory requirements summary, Human oversight
6. **Risk management:** this file, Annex A3; compliance/dpia_draft.md
7. **Logging and monitoring in use:** this file, Logging; workflow_documentation.md, Errors; post-deployment monitoring plan for the pilot (to write before rollout)
8. **Security and access:** app/mvp_documentation.md (header auth, review password); login for all tabs (Gradio auth or SSO) in the GTM plan (R2-13), before rollout
9. **Changes over the lifecycle:** decisions/decision_log.md
10. **Standards applied:** none; to write before rollout if any are used
11. **EU declaration of conformity:** not applicable (not high-risk; our reading, counsel confirms)

## Annex

### A1. Provider and deployer roles

| Party | Role (our assessment) | Why |
|---|---|---|
| Spreekorb | Provider of this AI system AND deployer | Builds the workbench on gpt-4o-mini and puts it into service under its own name, for its own staff |
| OpenAI | Provider of the general-purpose AI model (gpt-4o-mini) | Model behind the draft, the guide, the rewrite and the review insights |
| Cohere, Pinecone, n8n, Airtable, Notion, Render | Components and services | Rerank, how-to search, workflow, log store, review pages, app hosting. Their data protection side is R2-12 |
| Ayhan | Consultant who builds it for Spreekorb | Spreekorb owns the system and the decisions here |

Roles are our reading of Regulation (EU) 2024/1689 (EUR-Lex, see Legal basis), to be confirmed by counsel.

### A2. Art. 4 AI literacy

Since 2 February 2025, providers and deployers take measures to support sufficient AI literacy (White & Case, see Legal basis). Spreekorb is both.

| Measure | What it covers | Source and status |
|---|---|---|
| Team guide "How to review an AI draft" | One page: what to check (facts, placeholders, tone, promises, links never in the reply), when to edit or reject, guide feedback | R2-14, knowledgebase/09_how_to_review_an_ai_draft.pdf (source: knowledgebase/source/09_how_to_review_an_ai_draft.md); done 1 Dec 2026 |
| Training before use | What the assistant does, its limits, how to spot wrong drafts | Works agreement section 6 (04_works_agreement_ai.md) |
| The guide's escalation steps | When in doubt, do not send: set "Needs team lead". No match: "No matching procedure. Ask your team lead before you act." | 03_reply_guardrails.md section 5; workflow_documentation.md |

Why it matters: "need training" was the top reason against an AI draft assistant in the team pulse (synthetic, strategy/use_case_definition.md). Status: planned, nothing delivered yet (gap in Annex A3).

### A3. Gaps and next steps

| Gap | Risk | Fix | Owner | When |
|---|---|---|---|---|
| Login only on Business review: the Render URL is open; Email queue and Write or paste can be used by anyone with the link, the Business review tab needs one shared password (`REVIEW_PASSWORD`, demo level, since 30 Nov 2026). The two n8n test forms (no header auth) stay active until the project ends: known, accepted | Anyone can trigger LLM, Airtable and Notion calls; department reviews only with the shared password | Business review login done (shared password, R2-06, 30 Nov 2026); extend the login to all tabs (Gradio auth or SSO) in the GTM plan (R2-13, D9), before any real use; also the safeguard for the internal exception (guidelines point 87) | Ayhan with Spreekorb IT | Before any real use; accepted risk while synthetic (D7) |
| Art. 50(2) marking not in place for the pilot | A transparency duty is missed once real emails are drafted | Marking plan (section Art. 50 transparency): OpenAI watermark question, verbatim draft log, 200-token decision, counsel confirms; in the GTM plan (R2-13, D9) | Ayhan with Spreekorb legal counsel and IT; Chleo decides on the reply line | Before the pilot goes live |
| DPAs and hosting | Personal data reaches services without a DPA, region or transfer basis | GDPR documentation | Ayhan, Spreekorb data protection officer | R2-12, before real data |
| Works agreement not signed (draft 0.3) | Co-determination not met; logs cannot be used | Negotiate and sign 04_works_agreement_ai.md | Spreekorb management and works council | Before rollout |
| v5 draft misses critical escalations (H6, H7) | An unsafe draft reaches the agent | Prompt v6 escalation fix; the guide stays as safety net | Ayhan | GTM next sprint (D5) |
| Minimum group of 5 decided emails not in the n8n flow | A small group average can point to one person | Suppress figures below 5 in Aggregate Report | Ayhan | GTM, before real agent data (D6) |
| Works agreement asks for 5 agents per report; the flow counts decided emails and stores no agent IDs | A department figure can rest on fewer than 5 agents | Report only departments with at least 5 agents (headcount, not logs), or agree the email rule with the works council | Spreekorb management and works council | Before real agent data |
| Logged fields go beyond works agreement section 5 (edit_prompts, edit_count, handling_seconds, reviewer_note, guide_score) | Logging the works council has not agreed | Extend section 5 or drop the fields | Spreekorb management and works council | Before rollout |
| No deletion job for the 90-day retention (Airtable rows, n8n executions) | Logs kept longer than agreed | Scheduled deletion or anonymisation after the agreed period | Ayhan | With R2-12, before real data |
| No-names rule in free text and the Errors table relies on an admin spot-check; an LLM error text can quote email content | Names or customer data stay in logs and reach OpenAI via agent notes | Remove names and email addresses by code before storing and before the review LLM call; keep the spot-check | Ayhan | Before real data |
| Art. 4 measures partly in place (team guide R2-14 done 1 Dec 2026; no training yet) | Agents use drafts without knowing the limits | Training before use (works agreement section 6), with the team guide R2-14 | Ayhan; Spreekorb team leads | Before the pilot |
| Over-reliance on drafts (automation bias); pressure to use the tool | Agents approve without reading | Guide and training: read every draft; watch Approved % per department (UC2); opt-in pilot, 8 weeks, one team (works agreement sections 6, 7) | Spreekorb management and team leads | Pilot |
| Use changes | Any per-agent reporting = new classification, toward Annex III point 4 | Re-run this assessment; works council first | Spreekorb management | Before any change of purpose |
| Registration duty for self-assessed systems unclear (Omnibus) | A registration or documentation duty is missed if counsel reads UC2 or UC3 as inside Annex III | Legal check (Conformity Assessment Summary, registration note) | Spreekorb legal counsel | Before rollout |
| Annex IV wording not checked (EUR-Lex not reachable on 1 Dec 2026) | The documentation outline misses an Annex IV item | Align the outline with Annex IV | Ayhan | Before any formal use |

### A4. Where the first version's sections are now

compliance/dpia_draft.md uses the new names since 1 Dec 2026; older notes may still use the old section numbers.

| Old section | Now |
|---|---|
| Legal basis used | Risk classification + step-by-step reasoning, Legal basis used |
| 1. Provider and deployer roles | Annex A1 |
| 2. Classification | Risk classification + step-by-step reasoning, Classification (our assessment, not legal advice) |
| 3. Art. 50 transparency | Mandatory requirements summary, Art. 50 transparency |
| 4. Art. 4 AI literacy | Annex A2 |
| 5. Human oversight | Mandatory requirements summary, Human oversight |
| 6. Logging | Mandatory requirements summary, Logging |
| 7. Gaps and next steps | Annex A3 |
