Our assessment for an invented company (Spreekorb). Not legal advice; to be confirmed by Spreekorb's data protection officer (DPO) before real data.

# GDPR documentation: Spreekorb Email Workbench (R2-12)

**Status today:** the MVP runs on synthetic data only (data/README.md), so no customer personal data is processed today; tester timings are stored without names. This document is the plan for real use. No claim of compliance. AI Act side: compliance/eu_ai_act_compliance.md.

Structure: the five top-level sections follow the official deliverable list (GDPR Documentation). Content from the first version that fits no deliverable item is in the Annex. Old section numbers: see Annex A3.

## Data flow map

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

What each service receives, its hosting and transfer basis: Third-party / cross-border transfers.

## Processing activities register

Art. 30 GDPR style. Controller: Spreekorb (invented). Contact for data protection: Spreekorb DPO. Technical and organisational measures: Short DPIA, Measures. Legal bases as assessed in the Legal basis table below; where an activity was not assessed, it says so. Retention as proposed in the Retention table below. Transfer basis: no DPA is signed today (synthetic MVP); the planned basis is in Third-party / cross-border transfers.

| # | Activity | Purpose | Data subjects | Data categories | Legal basis (our assessment) | Retention | Recipients / processors | Transfer basis (planned) |
|---|---|---|---|---|---|---|---|---|
| P1 | Customer email triage and draft (UC1) | Answer the customer's request faster: AI queue, priority, reason and draft; a person decides | Customers | Email subject and body (first name, order number, free text; possibly health data), AI fields, draft, final reply | Art. 6(1)(b) GDPR, or Art. 6(1)(f) where there is no contract; Art. 9 for health data: DPO decides | 90 days proposed (Airtable, n8n); OpenAI up to 30 days | OpenAI, n8n host, Airtable, Render | OpenAI EU project; Airtable SCCs or EU tier; n8n EU host; Render Frankfurt |
| P2 | How-to guide retrieval (UC1) | Give the agent the right internal procedure for the email | Customers (the search query is built from their email) | Search query (AI queue, AI reason, subject, first 1,200 characters of the draft), query vector; procedures hold no personal data | Part of answering the request: same as P1 (our assessment) | Cohere 30 days; OpenAI up to 30 days; Pinecone stores procedures only | OpenAI (embeddings, guide), Pinecone, Cohere, n8n host | Pinecone SCCs and EU index; Cohere to confirm from the DPA; OpenAI EU project |
| P3 | Agent decision and edit logging, incl. handling time | Record the decision per email for quality checks and department reporting | Agents (no ID stored, but shift plans can link a timestamp to a person); customers (final reply) | status, edited, edit_count, edit_prompts, final_reply, reviewer_note, guide_useful, guide_why, locked_at, decided_at, handling_seconds | Employee data: basis and use limits through the works agreement; German employee-data basis open for the DPO | 90 days proposed (Airtable, n8n) | Airtable, n8n host; OpenAI for edit instructions (/rewrite) | Airtable SCCs or EU tier; n8n EU host; OpenAI EU project |
| P4 | Department review (UC2) | One-pager per department for business leads | Agents as a group; customers only if a note quotes them | Department aggregates; agent free text (edit_prompts, reviewer_note, guide feedback) for the AI themes; AI summary and recommendations | Employee data: as P3 (works agreement) | Notion: to agree with the DPO | OpenAI (Write Insights), Notion, QuickChart (counts only), business leads | Notion SCCs or EU tier; QuickChart: no personal data sent |
| P5 | Error logging | Find and fix failed runs | Customers, if an error text quotes the email | execution_id, workflow, node, error_message (300 characters, can quote email content), reference_code, execution_url | Not assessed yet; DPO decides (working assumption: same basis as P1, since errors arise while answering the email) | 90 days proposed (Airtable Errors) | Airtable, n8n host; admin only | Airtable SCCs or EU tier |
| P6 | Timing test with testers (R2-07) | Measure handling time by hand and with the workbench | Testers (3 volunteer neighbours, not classmates; below the group of 5, so results per mode, language and email, never per tester code) | Tester code, minutes, outcome and short notes per email (sheet); in the app the P1 and P3 data of their runs (synthetic emails only) | Voluntary participation after a data notice (evidence/tester_briefing_privacy.md); testers told about the post-test change on 1 Dec 2026 and agreed (verbal, recorded by Ayhan); legal basis not assessed yet (open point) | Airtable, n8n and Notion test data and the sheet until 31 Dec 2026, then deleted; repo copies (evidence/timing_test.csv, evidence/timing_test_airtable_export.csv) kept as the project record; OpenAI and Cohere up to 30 days | Airtable (US), n8n (Ironhack), OpenAI, Cohere, Notion, Render; Ayhan sees the raw data; the capstone repo holds the raw sheet and the export | None signed: test with synthetic emails only |

### Legal basis (our assessment)

| Who | Data | Basis (our assessment) | Open point |
|---|---|---|---|
| Customers | Email (first name, order number, free text), AI draft, final reply | Answering their own request: Art. 6(1)(b) GDPR, or Art. 6(1)(f) where there is no contract | Health data in an email (Art. 9): DPO decides |
| Employees (agents) | Per-email timestamps, edit_count, free text (edit_prompts, reviewer_note, guide_why) | Treat as employee data: no agent ID is stored, but shift plans can link a timestamp to a person. Basis and use limits through the works agreement | German employee-data basis (section 26 BDSG after CJEU C-34/21, our reading): open point for the DPO |

### Retention

| Data | Where | Period |
|---|---|---|
| Review queue rows and Errors | Airtable | 90 days proposed (works agreement draft, section 5; final period with DPO and works council) |
| Execution data | n8n | 90 days proposed (works agreement draft, section 5; final period with DPO and works council) |
| Prompts and outputs | OpenAI | Up to 30 days on many endpoints; Zero Data Retention if eligible |
| Query and procedures | Cohere | Deleted after 30 days unless requested otherwise |
| Department reviews | Notion | To agree with the DPO |

Gap from R2-11: no deletion job exists. Before real data: a scheduled n8n job that deletes or anonymises Airtable rows (clear email, draft, reply and free text; keep status and counts) and n8n executions after 90 days.

## Short DPIA for highest-risk processing

Short version for one processing. The full draft for the whole system (risk register R1 to R9, consultation, sign-off) is compliance/dpia_draft.md (R2-12b); its full review with the DPO and the works council is in the GTM plan (D8).

**Chosen processing:** AI processing of customer emails (P1, P2) together with the per-email handling data that can relate to agents (P3). **Why this one:** it meets or may meet all four screening criteria below (new technology, employee data, systematic processing, possible monitoring of workers), it covers both customers and agents, and every customer email would pass through it at rollout.

### Description and purpose (Art. 35(7)(a))

| Item | Content |
|---|---|
| Purpose | Faster, consistent first replies: AI draft and how-to guide, a person approves, edits or rejects every email |
| Data | Customer email (first name, order number, free text), AI fields, draft, final reply; per email: locked_at, decided_at, handling_seconds, edit_count, edit_prompts, reviewer_note |
| People | Customers who write in; support agents who use the workbench |
| Recipients | OpenAI, Cohere, Pinecone (query vector only), n8n host, Airtable, Render (Third-party / cross-border transfers) |
| Flow | Data flow map |
| Retention | 90 days proposed; providers up to 30 days (Retention) |

### Necessity and proportionality (Art. 35(7)(b))

- **Purpose is legitimate:** answering the customer's own request (P1 legal basis); timing per email only for department figures, never per person (works agreement section 4).
- **Less data where possible:** see Minimisation below. Attachments are not read; no agent ID is stored; Notion gets aggregates only.
- **Alternatives:** reply templates without AI, or more staff. AI draft with human approval was chosen (strategy/use_case_definition.md); the DPO confirms it is proportionate.
- **Transparency and rights:** Data subject rights support; privacy notice for customers to write; agents informed through the works agreement and training.

#### DPIA screening

| EDPB/WP29 criterion | Applies? |
|---|---|
| New technology | Yes: LLM, embeddings, rerank |
| Employee data | Yes: per-email timestamps and free text |
| Systematic processing | Likely at rollout: every customer email |
| Possible monitoring of workers | Possible: timestamps plus shift plans; mitigated, not removed |

Our assessment: DPIA recommended before real data. Check the German DSK list with the DPO. Guidance: DSK on AI and data protection, https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Daten-schutz.pdf

#### Minimisation

| Sent today | Cut or keep | When |
|---|---|---|
| (a) Search query to OpenAI embeddings and Cohere: includes subject and draft (names, order numbers) | Cut to queue + reason + topic only (topic field comes with prompt v6); re-check threshold 0.55 | Before rollout, n8n change, not now |
| (b) Free text: edit_prompts, reviewer_note, guide_why | No names: rule plus admin spot check; later removed by code (R2-11 gap) | Before real data |
| (c) Notion | Aggregates only, minimum group of 5 (D6); AI themes never quote notes | Before real agent data |
| (d) Attachments | Not read: subject and body text only | Keep |
| (e) Write or paste tab | Visible note "Synthetic test emails only, no real personal data" at the text box (header already says "Demo with synthetic emails only. No real customer data.") | BEFORE-TEST |

### Risks to people (Art. 35(7)(c))

Likelihood and severity in words, before the measures; same ratings as the risk register in compliance/dpia_draft.md (our assessment, the DPO confirms). Highest risks for this processing only; R6, R8 and R9 are in dpia_draft.md.

| Risk | Who | Likelihood | Severity |
|---|---|---|---|
| Customer data processed outside the EU without a DPA (dpia_draft R1) | Customers | High | Medium |
| Names or customer data in agent free text reach OpenAI and Notion (R2) | Customers, agents | Medium | Medium |
| Timestamps plus shift plans used to monitor an individual agent (R3) | Agents | Medium | High |
| A wrong or unsafe AI draft is sent, or agents approve without reading (R4) | Customers | Medium | High |
| Logs kept longer than needed (R5) | Customers, agents | High | Low |
| Health or other special-category data in an email reaches the LLM (R7) | Customers | Low | High |

### Measures (Art. 35(7)(d))

| Measure | Against | Status |
|---|---|---|
| A person approves, edits or rejects every email; nothing is sent automatically | R4 | In place |
| Code checks shown as flags; link allowlist; guide as second safety net; "No matching procedure" below 0.55 | R4 | In place |
| No agent name or ID stored; raw rows admin only (n8n/round2/workflow_documentation.md) | R3 | In place |
| Notion gets aggregates only; AI themes never quote agent notes | R2, R3 | Partly (aggregates in place; themes can still quote notes); planned before real data |
| Synthetic data only; Write or paste note "no real personal data, no names in notes" | R1, R2, R7 | In place (MVP) |
| DPAs with all processors; EU regions or SCCs plus transfer check | R1 | Planned, before real data |
| Names and email addresses removed by code before storing and before the review LLM call | R2 | Planned, before real data |
| Search query cut to queue, reason and topic | R1, R2 | Planned, before rollout |
| Minimum group of 5 in the flow (D6); works agreement covers the logged fields; no appraisal use (section 4) | R3, R9 | Planned, before real agent data |
| 90-day deletion or anonymisation job (Airtable, n8n) | R5 | Planned, before real data |
| Prompt v6 escalation fix (D5); team guide R2-14 and training; opt-in pilot | R4 | Planned |
| Guardrails (no comment on health); DPO rule for Art. 9 data; Zero Data Retention if eligible | R7 | Partly (guardrails in prompt v5); rest planned |
| SSO login; n8n test forms deactivated | R6 (unauthorised use) | Planned, before real data (D7) |

### Residual risk and conclusion

- Our assessment: with all planned measures in place, no risk stays high. Monitoring of agents (R3), wrong drafts (R4) and special-category data (R7) stay medium and need the DPO's view (compliance/dpia_draft.md, section 5).
- Today most measures are planned, not in place. Acceptable only while the data is synthetic (D6, D7, D8). No real customer or agent data before the planned measures, the works agreement and the DPO's advice.
- If any risk stays high after the measures, Spreekorb consults the supervisory authority before starting (Art. 36 GDPR).

### DPO consultation

Open. The DPO's advice (Art. 35(2) GDPR) is recorded in compliance/dpia_draft.md, section 6, during the GTM full review (D8). Works council and agent views: open (works agreement draft 0.3). Customer views are not sought in the pilot; the DPO decides if needed (Art. 35(9), dpia_draft.md section 8).

## Data subject rights support

### Rights and how we support them (Art. 15 to 22)

Where the data sits: Airtable (Review queue and Errors), n8n executions, Notion review pages, and provider copies at OpenAI and Cohere (up to 30 days). Pinecone holds procedures only, no personal data. "Find" for every right: search Airtable body, subject and final_reply for the email address, name or order number, note each email_id, then the Errors table, the n8n executions of those runs and any Notion review page whose themes quote the text (Request handling process below).

| Right | What we do (Airtable, n8n, providers) | Gap or open point |
|---|---|---|
| Art. 15 access | Export the person's Airtable rows (CSV) and Errors rows; add the n8n execution data of those runs; name the recipients (Third-party / cross-border transfers) | Provider copies cannot be exported by us; the DPO states the provider retention in the answer |
| Art. 16 rectification | Admin corrects the Airtable fields; n8n executions are not edited and expire with the retention period | The reply already sent cannot be changed; a correction goes out as a new reply |
| Art. 17 erasure | Delete the Airtable rows and Errors rows, the n8n execution data of those runs and any Notion page that quotes the text | OpenAI and Cohere keep content up to 30 days; the DPO says so in the answer |
| Art. 18 restriction | Today: status Dismissed by hand keeps a row out of the queue and the review (built for Round 1 rows) | A separate restriction marker is not built; DPO decides if Dismissed is enough |
| Art. 19 notification of recipients | Tell each processor that holds a copy (Airtable, n8n host; OpenAI and Cohere within 30 days) about the correction or deletion | Process with the DPAs (none signed today) |
| Art. 20 data portability | Where it applies (DPO decides): the person's Airtable rows as CSV | Open: the DPO decides when it applies |
| Art. 21 objection | DPO assesses objections where processing rests on Art. 6(1)(f); agents can also raise concerns via the works council; the DPO decides (our reading) | Open: DPO |
| Agents as data subjects | No agent ID stored, so rows cannot be found per person; the DPO decides how to answer | Open: DPO |

**Art. 22: no solely automated decision.** A person decides every reply: approve, edit or reject; nothing is sent automatically. The AI queue and priority are suggestions shown to the agent. The department review shows aggregates and makes no decision about a person. So no decision with legal or similarly significant effect is based solely on automated processing (our assessment, the DPO confirms).

### Request handling process

| Step | How |
|---|---|
| Who | The DPO; the agent forwards the email (03_reply_guardrails.md, section 1) |
| Deadline | The DPO answers within one month (Art. 12(3) GDPR; our reading, DPO confirms) |
| Find | Airtable: search body, subject and final_reply for the email address, name or order number; note each email_id. Check the Errors table and any Notion review page whose themes quote the text |
| Delete or export | Those rows; plus the n8n execution data of those runs (pasted rows: email_id P-<execution id>) |
| Provider side | OpenAI and Cohere keep content up to 30 days; the DPO says so in the answer |
| Agents | No agent ID stored; the DPO decides how to answer |

## Third-party / cross-border transfers

### Processors

"What it receives" is read from the node parameters in n8n/round2/spreekorb_email_workbench.json.

| Service | Role | What it receives in our flow | Hosted today (MVP) | DPA and transfer basis | Change for real use | Source |
|---|---|---|---|---|---|---|
| OpenAI (gpt-4o-mini, embeddings) | LLM and embeddings | Triage + Draft: subject and body. Write Guide: subject, body, AI queue and priority, draft, procedure. Rewrite Draft: agent instruction, current draft. Write Insights: aggregates, edit_prompts, reviewer_note, guide_why. Embeddings: search query (AI queue, AI reason, subject, first 1,200 characters of the draft) | Not documented; treat as non-EU until checked | DPA offered. API data not used for training by default; many endpoints keep content up to 30 days; Zero Data Retention for eligible customers. EU data residency: new API project with region Europe, eu.api.openai.com, in-region processing, 10% uplift for eligible models released from 5 Mar 2026 | EU project + DPA | https://www.iubenda.com/en/blog/openai-gdpr-compliance/ ; residency: https://developers.openai.com/api/docs/guides/data-residency.md |
| Airtable | Log store | Full Review queue row: email_id, subject, body, AI fields, draft_reply, guide, edit_prompts, final_reply, reviewer_note, guide_why, locked_at, decided_at, handling_seconds. Errors: node, error message (300 characters; can quote email content) | US region (MVP base) | DPA with EU SCCs. EU data residency only on Enterprise Scale, Frankfurt AWS | DPA; EU tier or SCCs plus transfer check | https://www.airtable.com/company/dpa ; https://blog.airtable.com/data-residency-for-airtable-customers/ ; Frankfurt AWS: https://support.airtable.com/docs/gdpr-at-airtable |
| n8n | Runs every step, stores executions | Everything, in each execution | Ironhack's self-hosted instance, region to confirm (open point) | n8n Cloud: DPA with SCCs, data in the EU. Self-hosted: n8n does not process the data, Spreekorb carries the duties | Own EU host or n8n Cloud EU | https://docs.n8n.io/privacy-and-security/privacy/ |
| Pinecone | How-to index | Only the 26 internal procedures (text, embeddings, metadata); in search the query vector only. No customer data stored | AWS us-east-1 | DPA with SCCs, operations US-based; the DPA forbids special-category data | EU region | https://pinecone.io/dpa |
| Cohere (rerank-v3.5) | Rerank | Search query (AI queue, AI reason, subject, first 1,200 characters of the draft) and 8 candidate procedures | Not documented | DPA on request via privacy@cohere.com; API data deleted after 30 days unless requested otherwise | DPA; query cut (Minimisation, under Short DPIA) | https://cohere.com/data-usage-policy |
| Notion | Review pages | KPIs, AI summary, AI themes, 3 recommendations, chart URLs. Aggregates only, no customer text or agent data; but the AI themes come from agent free text and can quote it (check) | Default US assumed (plan to confirm) | DPA with SCCs. Default US hosting, EU (Frankfurt) only on Enterprise | EU tier or SCCs plus transfer check | https://www.notion.com/help/gdpr-at-notion ; https://www.notion.com/help/data-residency |
| Render | Hosts the app | In transit: everything the agent pastes, sees or types. The app logs error types only (app/app.py) | EU region (per Ayhan, 1 Dec 2026) | DPA | Frankfurt | https://render.com/dpa |
| QuickChart | Chart images | Chart URL with counts and procedure labels; Notion and the app load it | Public service | Not checked: no personal data is sent; keep it that way | Counts only | n8n JSON, Aggregate Report |

### DPA and transfers

| Processor | DPA signed today | Transfer tool | Action before real data |
|---|---|---|---|
| OpenAI | No (synthetic MVP) | EU region (EU project) | DPA; EU project; check Zero Data Retention |
| Airtable | No (synthetic MVP) | EU SCCs, or EU region (Enterprise Scale) | DPA; choose region |
| n8n | No (Ironhack instance) | EU region (own host or Cloud EU) | Move off the Ironhack instance |
| Pinecone | No (synthetic MVP) | SCCs; EU region index | DPA; EU index |
| Cohere | No (synthetic MVP) | To confirm from the DPA | Request DPA |
| Notion | No (synthetic MVP) | SCCs, or EU region (Enterprise) | DPA; choose region |
| Render | No (synthetic MVP) | EU region (Frankfurt) | DPA; Frankfurt |
| QuickChart | n/a (no personal data sent) | n/a, counts only | Keep counts only |

## Annex

### A1. Works council

| Item | Status |
|---|---|
| Co-determination | BetrVG section 87(1) no. 6: agreement likely needed before rollout (our assessment, counsel confirms) |
| Works agreement | Draft 0.3 (04_works_agreement_ai.md), not signed |
| Logged fields (R2-11 gap) | edit_prompts, edit_count, handling_seconds, reviewer_note, guide_score, also guide_useful and guide_why go beyond section 5 |
| Group size (R2-11 gap) | Section 4 asks for 5 agents; the flow counts decided emails (D6) |

### A2. Action list

**BEFORE THE TIMING TEST (synthetic, demo)**

| Item | Why | Owner | When |
|---|---|---|---|
| Note "Synthetic test emails only, no real personal data" at the Write or paste text box (done); same line, "no names in notes" and the data notice (evidence/tester_briefing_privacy.md) in the tester briefing; times reported per mode, language and email, never per tester code (briefing aligned 1 Dec 2026) | Testers type free text there | Ayhan | Before the timing test |

**BEFORE REAL DATA / ROLLOUT**

| Item | Why | Owner | When |
|---|---|---|---|
| Sign DPAs with all processors | None signed | Spreekorb DPO | Before real data |
| EU regions (OpenAI, Pinecone, Render, n8n; Airtable and Notion EU tier or SCCs); confirm the n8n region (Render: EU region, per Ayhan, 1 Dec 2026) | Data leaves the EU | Ayhan, Spreekorb IT | Before real data |
| 90-day deletion job (Airtable, n8n) | R2-11 gap | Ayhan | Before real data |
| Search query cut; names removed by code | Minimisation (Short DPIA) | Ayhan | Before rollout |
| Minimum group of 5 | D6 | Ayhan | Before real agent data |
| DPIA, record of processing, privacy notices, employee-data basis | Processing activities register, Short DPIA | Spreekorb DPO | Before real data |
| Works agreement: fields, group rule; sign | Annex A1 | Management, works council | Before rollout |
| SSO login; deactivate n8n test forms | D7 | Ayhan, Spreekorb IT | Before real data |
| Legal basis for error logging (P5) and the timing test (P6); restriction marker (Art. 18) | Not assessed yet | Spreekorb DPO | Before real data |

### A3. Where the first version's sections are now

compliance/dpia_draft.md uses the new names since 1 Dec 2026; older notes may still use the old section numbers.

| Old section | Now |
|---|---|
| 1. Processors | Third-party / cross-border transfers, Processors |
| 2. Data flow | Data flow map |
| 3. Legal basis | Processing activities register, Legal basis |
| 4. DPA and transfers | Third-party / cross-border transfers, DPA and transfers |
| 5. Retention | Processing activities register, Retention |
| 6. Minimisation | Short DPIA for highest-risk processing, Minimisation |
| 7. Data subject requests | Data subject rights support, Request handling process |
| 8. DPIA screening | Short DPIA for highest-risk processing, DPIA screening |
| 9. Works council | Annex A1 |
| 10. Action list | Annex A2 |
