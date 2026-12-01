Our assessment for an invented company (Spreekorb). Not legal advice; to be confirmed by Spreekorb's data protection officer (DPO) before real data.

# GDPR documentation: Spreekorb Email Workbench (R2-12)

**Status today:** the MVP runs on synthetic data only (data/README.md), so no customer personal data is processed today; tester timings are stored without names. This document is the plan for real use. No claim of compliance. AI Act side: compliance/eu_ai_act_compliance.md.

## 1. Processors

"What it receives" is read from the node parameters in n8n/round2/spreekorb_email_workbench.json.

| Service | Role | What it receives in our flow | Hosted today (MVP) | DPA and transfer basis | Change for real use | Source |
|---|---|---|---|---|---|---|
| OpenAI (gpt-4o-mini, embeddings) | LLM and embeddings | Triage + Draft: subject and body. Write Guide: subject, body, AI queue and priority, draft, procedure. Rewrite Draft: agent instruction, current draft. Write Insights: aggregates, edit_prompts, reviewer_note, guide_why. Embeddings: search query (AI queue, AI reason, subject, first 1,200 characters of the draft) | Not documented; treat as non-EU until checked | DPA offered. API data not used for training by default; many endpoints keep content up to 30 days; Zero Data Retention for eligible customers. EU data residency: new API project with region Europe, eu.api.openai.com, in-region processing, 10% uplift for eligible models released from 5 Mar 2026 | EU project + DPA | https://www.iubenda.com/en/blog/openai-gdpr-compliance/ ; residency: https://developers.openai.com/api/docs/guides/data-residency.md |
| Airtable | Log store | Full Review queue row: email_id, subject, body, AI fields, draft_reply, guide, edit_prompts, final_reply, reviewer_note, guide_why, locked_at, decided_at, handling_seconds. Errors: node, error message (300 characters; can quote email content) | US region (MVP base) | DPA with EU SCCs. EU data residency only on Enterprise Scale, Frankfurt AWS | DPA; EU tier or SCCs plus transfer check | https://www.airtable.com/company/dpa ; https://blog.airtable.com/data-residency-for-airtable-customers/ ; Frankfurt AWS: https://support.airtable.com/docs/gdpr-at-airtable |
| n8n | Runs every step, stores executions | Everything, in each execution | Ironhack's self-hosted instance, region to confirm (open point) | n8n Cloud: DPA with SCCs, data in the EU. Self-hosted: n8n does not process the data, Spreekorb carries the duties | Own EU host or n8n Cloud EU | https://docs.n8n.io/privacy-and-security/privacy/ |
| Pinecone | How-to index | Only the 26 internal procedures (text, embeddings, metadata); in search the query vector only. No customer data stored | AWS us-east-1 | DPA with SCCs, operations US-based; the DPA forbids special-category data | EU region | https://pinecone.io/dpa |
| Cohere (rerank-v3.5) | Rerank | Search query (AI queue, AI reason, subject, first 1,200 characters of the draft) and 8 candidate procedures | Not documented | DPA on request via privacy@cohere.com; API data deleted after 30 days unless requested otherwise | DPA; query cut (section 6) | https://cohere.com/data-usage-policy |
| Notion | Review pages | KPIs, AI summary, AI themes, 3 recommendations, chart URLs. Aggregates only, no customer text or agent data; but the AI themes come from agent free text and can quote it (check) | Default US assumed (plan to confirm) | DPA with SCCs. Default US hosting, EU (Frankfurt) only on Enterprise | EU tier or SCCs plus transfer check | https://www.notion.com/help/gdpr-at-notion ; https://www.notion.com/help/data-residency |
| Render | Hosts the app | In transit: everything the agent pastes, sees or types. The app logs error types only (app/app.py) | Service region: to confirm in the dashboard | DPA | Frankfurt | https://render.com/dpa |
| QuickChart | Chart images | Chart URL with counts and procedure labels; Notion and the app load it | Public service | Not checked: no personal data is sent; keep it that way | Counts only | n8n JSON, Aggregate Report |

## 2. Data flow

```mermaid
flowchart LR
  A["App on Render"] -->|"customer email: first name, order number, free text; agent free text: edit_prompts, reviewer_note, guide_why"| N["n8n"]
  N -->|"email, AI draft, guide"| A
  N -->|"customer email, AI draft, edit instruction, search text; review: aggregates + agent free text"| O["OpenAI"]
  N -->|"query vector only"| P["Pinecone"]
  N -->|"search query, 8 procedures"| C["Cohere"]
  N -->|"customer email, AI draft, final reply, agent free text, per-email timestamps locked_at, decided_at, handling_seconds"| T["Airtable"]
  N -->|"aggregates, AI themes"| M["Notion"]
  M -->|"counts only"| Q["QuickChart"]
```

Customer text is not sent to Notion or QuickChart. AI themes come from agent free text and could quote customer data until names are removed by code (R2-11 gap).

## 3. Legal basis (our assessment)

| Who | Data | Basis (our assessment) | Open point |
|---|---|---|---|
| Customers | Email (first name, order number, free text), AI draft, final reply | Answering their own request: Art. 6(1)(b) GDPR, or Art. 6(1)(f) where there is no contract | Health data in an email (Art. 9): DPO decides |
| Employees (agents) | Per-email timestamps, edit_count, free text (edit_prompts, reviewer_note, guide_why) | Treat as employee data: no agent ID is stored, but shift plans can link a timestamp to a person. Basis and use limits through the works agreement | German employee-data basis (section 26 BDSG after CJEU C-34/21, our reading): open point for the DPO |

## 4. DPA and transfers

| Processor | DPA signed today | Transfer tool | Action before real data |
|---|---|---|---|
| OpenAI | No (synthetic MVP) | EU region (EU project) | DPA; EU project; check Zero Data Retention |
| Airtable | No (synthetic MVP) | EU SCCs, or EU region (Enterprise Scale) | DPA; choose region |
| n8n | No (Ironhack instance) | EU region (own host or Cloud EU) | Move off the Ironhack instance |
| Pinecone | No (synthetic MVP) | SCCs; EU region index | DPA; EU index |
| Cohere | No (synthetic MVP) | To confirm from the DPA | Request DPA |
| Notion | No (synthetic MVP) | SCCs, or EU region (Enterprise) | DPA; choose region |
| Render | No (synthetic MVP) | EU region (Frankfurt) | DPA; Frankfurt |

## 5. Retention

| Data | Where | Period |
|---|---|---|
| Review queue rows and Errors | Airtable | 90 days proposed (works agreement draft, section 5; final period with DPO and works council) |
| Execution data | n8n | 90 days proposed (works agreement draft, section 5; final period with DPO and works council) |
| Prompts and outputs | OpenAI | Up to 30 days on many endpoints; Zero Data Retention if eligible |
| Query and procedures | Cohere | Deleted after 30 days unless requested otherwise |
| Department reviews | Notion | To agree with the DPO |

Gap from R2-11: no deletion job exists. Before real data: a scheduled n8n job that deletes or anonymises Airtable rows (clear email, draft, reply and free text; keep status and counts) and n8n executions after 90 days.

## 6. Minimisation

| Sent today | Cut or keep | When |
|---|---|---|
| (a) Search query to OpenAI embeddings and Cohere: includes subject and draft (names, order numbers) | Cut to queue + reason + topic only (topic field comes with prompt v6); re-check threshold 0.55 | Before rollout, n8n change, not now |
| (b) Free text: edit_prompts, reviewer_note, guide_why | No names: rule plus admin spot check; later removed by code (R2-11 gap) | Before real data |
| (c) Notion | Aggregates only, minimum group of 5 (D6); AI themes never quote notes | Before real agent data |
| (d) Attachments | Not read: subject and body text only | Keep |
| (e) Write or paste tab | Visible note "Synthetic test emails only, no real personal data" at the text box (header already says "Demo with synthetic emails only. No real customer data.") | BEFORE-TEST |

## 7. Data subject requests

| Step | How |
|---|---|
| Who | The DPO; the agent forwards the email (03_reply_guardrails.md, section 1) |
| Deadline | The DPO answers within one month (Art. 12(3) GDPR; our reading, DPO confirms) |
| Find | Airtable: search body, subject and final_reply for the email address, name or order number; note each email_id. Check the Errors table and any Notion review page whose themes quote the text |
| Delete or export | Those rows; plus the n8n execution data of those runs (pasted rows: email_id P-<execution id>) |
| Provider side | OpenAI and Cohere keep content up to 30 days; the DPO says so in the answer |
| Agents | No agent ID stored; the DPO decides how to answer |

## 8. DPIA screening

| EDPB/WP29 criterion | Applies? |
|---|---|
| New technology | Yes: LLM, embeddings, rerank |
| Employee data | Yes: per-email timestamps and free text |
| Systematic processing | Likely at rollout: every customer email |
| Possible monitoring of workers | Possible: timestamps plus shift plans; mitigated, not removed |

Our assessment: DPIA recommended before real data. Check the German DSK list with the DPO. Guidance: DSK on AI and data protection, https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Daten-schutz.pdf

## 9. Works council

| Item | Status |
|---|---|
| Co-determination | BetrVG section 87(1) no. 6: agreement likely needed before rollout (our assessment, counsel confirms) |
| Works agreement | Draft 0.3 (04_works_agreement_ai.md), not signed |
| Logged fields (R2-11 gap) | edit_prompts, edit_count, handling_seconds, reviewer_note, guide_score, also guide_useful and guide_why go beyond section 5 |
| Group size (R2-11 gap) | Section 4 asks for 5 agents; the flow counts decided emails (D6) |

## 10. Action list

**BEFORE THE TIMING TEST (synthetic, demo)**

| Item | Why | Owner | When |
|---|---|---|---|
| Note "Synthetic test emails only, no real personal data" at the Write or paste text box (done); same line, "no names in notes" and the data notice (evidence/tester_briefing_privacy.md) in the tester briefing; times reported per mode and language, never per tester | Testers type free text there | Ayhan | Before the timing test |

**BEFORE REAL DATA / ROLLOUT**

| Item | Why | Owner | When |
|---|---|---|---|
| Sign DPAs with all processors | None signed | Spreekorb DPO | Before real data |
| EU regions (OpenAI, Pinecone, Render, n8n; Airtable and Notion EU tier or SCCs); confirm n8n and Render regions | Data leaves the EU | Ayhan, Spreekorb IT | Before real data |
| 90-day deletion job (Airtable, n8n) | R2-11 gap | Ayhan | Before real data |
| Search query cut; names removed by code | Section 6 | Ayhan | Before rollout |
| Minimum group of 5 | D6 | Ayhan | Before real agent data |
| DPIA, record of processing, privacy notices, employee-data basis | Sections 3, 8 | Spreekorb DPO | Before real data |
| Works agreement: fields, group rule; sign | Section 9 | Management, works council | Before rollout |
| SSO login; deactivate n8n test forms | D7 | Ayhan, Spreekorb IT | Before real data |
