Our draft for an invented company (Spreekorb). Not legal advice; the DPIA is Spreekorb's as controller and is completed with its data protection officer (DPO) before real data.

# DPIA draft: Spreekorb Email Workbench (R2-12b)

**Status:** draft 0.1, 30 Nov 2026. The MVP runs on synthetic data only, so this draft prepares the real DPIA; it does not replace it. Full review with the DPO and the works council in the GTM plan (decision D8). Builds on compliance/gdpr_documentation.md (R2-12) and compliance/eu_ai_act_compliance.md (R2-11). No claim of compliance.

## 1. Status and owner

| Item | Who or what |
|---|---|
| Controller | Spreekorb (management signs) |
| Advice | Spreekorb DPO (Art. 35(2) GDPR) |
| Draft | Ayhan (consultant) |
| Why a DPIA | Screening in gdpr_documentation.md (Short DPIA for highest-risk processing, DPIA screening): new technology, employee data, systematic processing, possible monitoring of workers. DPIA recommended before real data; DSK list check open with the DPO |
| When | Before real data; full review in GTM (D8) |

## 2. Description (Art. 35(7)(a))

| Item | Content |
|---|---|
| Purpose | Faster, consistent first replies to customer emails: AI draft and how-to guide, a person approves, edits or rejects (UC1); department review for business leads (UC2) |
| Scope | Email channel, pilot: one team, 8 weeks, opt-in (works agreement section 7) |
| People affected | Customers who write in; support agents; business leads (readers) |
| Data | Customer email (first name, order number, free text), AI draft, final reply; per-email timestamps (locked_at, decided_at, handling_seconds), edit_count; agent free text (edit_prompts, reviewer_note, guide_why); department aggregates |
| Recipients | OpenAI, Airtable, n8n host, Pinecone, Cohere, Notion, Render, QuickChart (gdpr_documentation.md, Third-party / cross-border transfers) |
| Flow | gdpr_documentation.md, Data flow map |
| Retention | 90 days proposed (gdpr_documentation.md, Processing activities register, Retention) |

## 3. Necessity and proportionality (Art. 35(7)(b))

| Question | Answer (our assessment) |
|---|---|
| Legitimate purpose? | Yes: answering the customer's own request; department quality reporting |
| Could less data do it? | Partly. Search query cut, no names in free text, aggregates only (gdpr_documentation.md, Short DPIA, Minimisation) |
| Alternatives considered | Reply templates without AI; more staff. AI draft with human approval was chosen (strategy/use_case_definition.md); DPO to confirm it is proportionate |
| Legal basis | gdpr_documentation.md, Processing activities register, Legal basis; employee-data basis open for the DPO |
| Rights | Data subject requests: gdpr_documentation.md, Data subject rights support |
| Transparency | Customers: privacy notice to write; whether replies must be marked as AI-assisted is open with counsel (R2-11, Art. 50(2)). Agents: works agreement, training, team guide (R2-14) |
| Processors | DPAs and transfers: gdpr_documentation.md, Third-party / cross-border transfers |

## 4. Risk register (Art. 35(7)(c))

Scale (our assessment): likelihood and severity low, medium or high. Level before the measures: High if one is high and the other at least medium; Low if both are low; otherwise Medium. After = our assessment once the measures are in place.

| # | Risk | Who | Likelihood | Severity | Before | Measures | After |
|---|---|---|---|---|---|---|---|
| R1 | Customer data processed outside the EU without a DPA | Customers | High | Medium | High | DPAs; EU regions; SCCs plus transfer check | Low |
| R2 | Names or customer data in agent free text reach OpenAI and Notion | Customers, agents | Medium | Medium | Medium | Remove names by code; insights never quote notes; spot check | Low |
| R3 | Timestamps plus shift plans used to monitor an individual agent | Agents | Medium | High | High | No agent IDs; minimum group of 5 (D6); admin-only rows; works agreement section 5 extended to the logged fields or the fields dropped; purpose limit and no appraisal use (works agreement section 4) | Medium |
| R4 | Wrong or unsafe AI draft is sent (wrong facts, promise, missed escalation), or agents approve without reading (automation bias, pressure to use the tool) | Customers | Medium | High | High | Person approves every reply; guardrails; code checks; guide as safety net; prompt v6 (D5); training and team guide (R2-14); opt-in pilot | Medium |
| R5 | Logs kept longer than needed | Customers, agents | High | Low | Medium | 90-day deletion or anonymisation job | Low |
| R6 | Unauthorised use: public app URL, test forms without header auth | Customers, agents | Medium | Medium | Medium | SSO login; deactivate the n8n test forms | Low |
| R7 | Health or other special-category data in an email reaches the LLM | Customers | Low | High | Medium | Guardrails (no comment on health); DPO rule; Zero Data Retention if eligible | Medium |
| R8 | A data subject request cannot be fully met (provider copies, n8n executions) | Customers | Medium | Low | Medium | Request process (gdpr_documentation.md, Data subject rights support); provider retention stated in the answer | Low |
| R9 | Small groups in the department review point to one person | Agents | Medium | Medium | Medium | Minimum group of 5 in the flow (D6); headcount rule with the works council (After Low depends on that agreement) | Low |

## 5. Measures and residual risk

- Most measures are in the action list of gdpr_documentation.md (Annex A2, "before real data"); the others (prompt v6, training and team guide, AI marking check, works agreement fields) are gaps in eu_ai_act_compliance.md (Annex A3). Most are not in place today (in place: human decision on every email, code checks, no agent IDs, synthetic data only; gdpr_documentation.md, Short DPIA, Measures): acceptable only while the data is synthetic (D6, D7, D8).
- Our assessment: with all measures in place, no residual risk stays high. R3 (monitoring), R4 (drafts) and R7 (special-category data) stay medium and need the DPO's view.
- Decision rule: if any risk stays high after the measures, Spreekorb consults the supervisory authority before starting (Art. 36 GDPR).

## 6. Consultation

| Who | How | Status |
|---|---|---|
| DPO | Advice recorded in this document (Art. 35(2)) | Open |
| Works council | BetrVG section 87(1) no. 6 (our assessment); works agreement draft 0.3 | Open |
| Agents | Views through the works council and anonymous pilot feedback (Art. 35(9), works agreement section 7) | Open |

## 7. Sign-off and review

| Step | Name and date |
|---|---|
| DPO advice | ____________ |
| Management decision | ____________ |
| Works agreement signed (management and works council) | ____________ |

Review after the pilot, then every 6 months (works agreement section 7), and before any change of purpose or data (Art. 35(11)).

## 8. Open for the GTM full review (D8)

- DSK list check and the final yes or no on a mandatory DPIA (DPO).
- Likelihood and severity ratings confirmed by the DPO; R3, R4 and R7 residual risk.
- Employee-data basis (section 26 BDSG after CJEU C-34/21, our reading).
- Privacy notice for customers; information for agents.
- Customer views not sought in the pilot; DPO to decide if needed (Art. 35(9)).
- Evidence that each measure is in place (DPAs, regions, deletion job, login, minimum group of 5).
