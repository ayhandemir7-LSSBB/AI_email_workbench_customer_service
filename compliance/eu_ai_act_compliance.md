Our assessment for an invented company (Spreekorb). Not legal advice; to be confirmed by Spreekorb's legal counsel before rollout.

# EU AI Act assessment: Spreekorb Email Workbench (R2-11)

Scope: UC1 and UC2 as built, UC3 as pitched (strategy/use_case_definition.md). Synthetic data only today. No claim of compliance.

## Legal basis used

| Legal fact | Applies | Source |
|---|---|---|
| The AI Act is Regulation (EU) 2024/1689, amended by the Digital Omnibus on AI (in force July 2026) | Amendment since July 2026 | EUR-Lex: https://eur-lex.europa.eu/eli/reg/2024/1689/oj |
| Annex III high-risk obligations (incl. employment) apply from 2 December 2027, not 2 August 2026 | From 2 December 2027 | Orrick, Jul 2026: https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes |
| Art. 50 transparency obligations apply | Since 2 August 2026 | Goodwin, Aug 2026: https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force |
| Art. 4 AI literacy: providers and deployers take measures to support sufficient AI literacy, not ensure a level per person | Since 2 February 2025 | White & Case: https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act |

Works council rules come from the Spreekorb works agreement draft (knowledgebase/source/04_works_agreement_ai.md), not from the AI Act.

## 1. Provider and deployer roles

| Party | Role (our assessment) | Why |
|---|---|---|
| Spreekorb | Provider of this AI system AND deployer | Builds the workbench on gpt-4o-mini and puts it into service under its own name, for its own staff |
| OpenAI | Provider of the general-purpose AI model (gpt-4o-mini) | Model behind the draft, the guide, the rewrite and the review insights |
| Cohere, Pinecone, n8n, Airtable, Notion, Render | Components and services | Rerank, how-to search, workflow, log store, review pages, app hosting. Their data protection side is R2-12 |
| Ayhan | Consultant who builds it for Spreekorb | Spreekorb owns the system and the decisions here |

Roles are our reading of Regulation (EU) 2024/1689 (EUR-Lex, see Legal basis), to be confirmed by counsel.

## 2. Classification (our assessment, not legal advice)

The Art. 5 and Annex III readings below are our reading of the Regulation, not a cited source; to be confirmed by counsel.

| Use case | What AI does | Who is affected | Risk class (our assessment) | Why | Red line |
|---|---|---|---|---|---|
| UC1 Agent workbench | Drafts a reply and a how-to guide; the agent approves, edits or rejects; nothing is sent automatically | Support agents (users); customers (get the agent's reply) | Not prohibited (Art. 5); not Annex III; transparency see section 3 | A drafting aid for a person who decides. Customers do not interact with the AI directly; agents know (app label "AI draft, a person decides") | Auto-send; any use of the logs to assess agents |
| UC2 Department review | Counts KPIs in code; AI writes a summary, themes and 3 recommendations from aggregates and agent notes | Business leads (readers); agents as a group | Not Annex III point 4 (employment) | Aggregates per department, minimum group of 5 decided emails (D6), business leads only. Not used to evaluate individual workers | Any per-agent use (ranking, appraisal, monitoring) moves it toward Annex III point 4 and needs works council consent (BetrVG section 87(1) no. 6, 04_works_agreement_ai.md) |
| UC3 Team view (pitched only) | CSAT, response time and AI adoption intent per team | Team leads; agents as a team | Same as UC2, only while the red line holds | Team level only, never per person | Same red line, stronger: team level only, minimum group of 5 agents (works agreement section 4), works council agreement first, no build before it |

Note on UC2: the minimum group of 5 decided emails is not yet in the n8n flow (decision D6, deferred to GTM). Acceptable only while the data is synthetic; it must be in the flow before real agent data is used. The works agreement draft (section 4) asks for 5 agents; the flow stores no agent IDs, so it cannot count agents (gap in section 7).

## 3. Art. 50 transparency

Art. 50 transparency obligations apply since 2 August 2026 (Goodwin, see Legal basis).

| Who | What they see today | Source |
|---|---|---|
| Customers | No direct contact with the AI. They get a reply that an agent reviewed, edited if needed, and sent as their own text | n8n/round2/workflow_documentation.md |
| Support agents | The app header, above every tab, says "AI draft, a person decides. Nothing is sent automatically." | app/app.py |
| Business leads | The review page says the recommendations are AI-written and a person decides | n8n/round2/workflow_documentation.md |

**Open point for legal check:** whether Art. 50(2) machine-readable marking applies to AI-drafted reply text that a person reviews and sends.

**Our choice anyway** (whatever the legal answer):
- An optional line in the reply template saying that AI assisted the reply. Decision for Chleo; Legal words it, because the Reply Guardrails (03_reply_guardrails.md, section 2) ban "as an AI" phrasing.
- The label in the app stays on every draft.
- The team guide (R2-14) tells agents that they send the reply and are responsible for it.

## 4. Art. 4 AI literacy

Since 2 February 2025, providers and deployers take measures to support sufficient AI literacy (White & Case, see Legal basis). Spreekorb is both.

| Measure | What it covers | Source and status |
|---|---|---|
| Team guide "How to review an AI draft" | One page: what to check (facts, placeholders, tone, promises, links never in the reply), when to edit or reject, guide feedback | R2-14, knowledgebase/source/09_how_to_review_an_ai_draft.md (to do) |
| Training before use | What the assistant does, its limits, how to spot wrong drafts | Works agreement section 6 (04_works_agreement_ai.md) |
| The guide's escalation steps | When in doubt, do not send: set "Needs team lead". No match: "No matching procedure. Ask your team lead before you act." | 03_reply_guardrails.md section 5; workflow_documentation.md |

Why it matters: "need training" was the top reason against an AI draft assistant in the team pulse (synthetic, strategy/use_case_definition.md). Status: planned, nothing delivered yet (gap in section 7).

## 5. Human oversight

| Control | How it works | Where |
|---|---|---|
| Approve / edit / reject per email | The agent decides every email. Edit by prompt changes tone and wording only; a request for a promise, amount, guarantee or new fact is not applied | /rewrite and /save webhooks |
| Nothing sent automatically | The workbench has no send step; a reply leaves Spreekorb only as the agent's own text | app label, workflow_documentation.md |
| Code checks shown as flags | Banned phrases, placeholders, length (also sign-off, em dash); shown to the agent, never fixed silently | Draft Checks, Rewrite Checks |
| Links only from the retrieved procedure | Link allowlist in code; internal ops links only in the guide for the agent, never in a customer reply | Check Links |
| No match below 0.55 | Below the rerank threshold 0.55 the guide says "No matching procedure" and shows no links | Pick Procedure (threshold provisional, n = 12) |
| Critical cases: the guide flags them | The guide names the hand-over (PS-06: team lead now; CS-07: legal team, holding reply only). The agent must read it: the v5 draft does not escalate reliably (known limit below) | how-to procedures |

**Known limit (stress test, evidence/stress_test_results.csv):** in H6 (safety) and H7 (legal + status) the prompt v5 draft did not escalate. H6 gave safety advice and a refund hint; H7 promised an update by Friday. The guide picked PS-06 (0.675) and CS-07 (0.635) and caught both. This is why the human stays in the loop: the guide is a second safety net and the agent decides. The draft fix is prompt v6 (GTM next sprint, decision D5); v5 stays frozen. With 8 hard emails this shows a risk, not a rate.

## 6. Logging

| What | Where | Content |
|---|---|---|
| Per email | Airtable Review queue | model (model and prompt version: gpt-4o-mini, prompt v5), quality_flags, guide_sources, guide_score, status, decided_at, edit_prompts; also edit_count and timing per email (locked_at, handling_seconds) |
| Per run | n8n executions | Each workflow run; admin only |
| Per failure | Airtable Errors table | execution_id, node, error message cut to 300 characters, reference code; admin only |

- **No agent names or IDs.** No field stores who handled an email. Free-text fields (edit_prompts, reviewer_note) must hold no names; this is a rule, not a technical block, so the admin spot-checks them.
- **Use:** aggregated department reporting only. Never ranking, appraisal or monitoring of individual agents (works agreement section 4).
- **Works agreement:** section 5 lists queue, priority, draft, final reply, status and time stamps. edit_prompts, edit_count, handling_seconds, reviewer_note and guide_score go beyond it (gap in section 7).
- **Retention:** 90 days in the works agreement draft (section 5); the final period, also for n8n executions, is set in R2-12 with the data protection officer and the works council.

## 7. Gaps and next steps

| Gap | Risk | Fix | Owner | When |
|---|---|---|---|---|
| No app login yet: the Render URL is open; Email queue and Write or paste can be used by anyone with the link, the Business review tab needs one shared password (`REVIEW_PASSWORD`, demo level, since 30 Nov 2026). The two n8n test forms (no header auth) stay active until the project ends: known, accepted | Anyone can trigger LLM, Airtable and Notion calls; department reviews only with the shared password | Login before any real use (Gradio auth or SSO), separate card (moved out of R2-11) | Ayhan with Spreekorb IT | Before any real use; accepted risk while synthetic (D7) |
| Art. 50(2) marking unclear | A transparency duty is missed | Legal check (section 3); meanwhile app label and the optional reply line | Spreekorb legal counsel; Chleo decides on the line | Before rollout |
| DPAs and hosting | Personal data reaches services without a DPA, region or transfer basis | GDPR documentation | Ayhan, Spreekorb data protection officer | R2-12, before real data |
| Works agreement not signed (draft 0.3) | Co-determination not met; logs cannot be used | Negotiate and sign 04_works_agreement_ai.md | Spreekorb management and works council | Before rollout |
| v5 draft misses critical escalations (H6, H7) | An unsafe draft reaches the agent | Prompt v6 escalation fix; the guide stays as safety net | Ayhan | GTM next sprint (D5) |
| Minimum group of 5 decided emails not in the n8n flow | A small group average can point to one person | Suppress figures below 5 in Aggregate Report | Ayhan | GTM, before real agent data (D6) |
| Works agreement asks for 5 agents per report; the flow counts decided emails and stores no agent IDs | A department figure can rest on fewer than 5 agents | Report only departments with at least 5 agents (headcount, not logs), or agree the email rule with the works council | Spreekorb management and works council | Before real agent data |
| Logged fields go beyond works agreement section 5 (edit_prompts, edit_count, handling_seconds, reviewer_note, guide_score) | Logging the works council has not agreed | Extend section 5 or drop the fields | Spreekorb management and works council | Before rollout |
| No deletion job for the 90-day retention (Airtable rows, n8n executions) | Logs kept longer than agreed | Scheduled deletion or anonymisation after the agreed period | Ayhan | With R2-12, before real data |
| No-names rule in free text and the Errors table relies on an admin spot-check; an LLM error text can quote email content | Names or customer data stay in logs and reach OpenAI via agent notes | Remove names and email addresses by code before storing and before the review LLM call; keep the spot-check | Ayhan | Before real data |
| Art. 4 measures planned, not done (team guide R2-14 to do, no training yet) | Agents use drafts without knowing the limits | Finish R2-14; training before use (works agreement section 6) | Ayhan; Spreekorb team leads | Before the pilot |
| Over-reliance on drafts (automation bias); pressure to use the tool | Agents approve without reading | Guide and training: read every draft; watch Approved % per department (UC2); opt-in pilot, 8 weeks, one team (works agreement sections 6, 7) | Spreekorb management and team leads | Pilot |
| Use changes | Any per-agent reporting = new classification, toward Annex III point 4 | Re-run this assessment; works council first | Spreekorb management | Before any change of purpose |
