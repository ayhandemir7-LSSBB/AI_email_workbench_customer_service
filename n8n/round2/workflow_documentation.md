# n8n Round 2 workflow documentation: Spreekorb Email Workbench

Setup steps: `n8n/round2/workbench_setup.md`. Synthetic data only. This file is built per card: R2-02 Airtable, R2-03 How-to upload, R2-04 Email Workbench, R2-05 Business review (sections below).

## Airtable

Base **Spreekorb Email Triage**, 2 tables: **Review queue** (one row per email) and **Errors** (one row per failed n8n run). Fields and types as built on 30 Nov 2026 (`workbench_setup.md` section 2, on top of the Round 1 fields in `n8n/airtable_setup.md`). Base and table ids stay in n8n, not in this repo.

Types were read from the live base on 30 Nov 2026. Three differ from the Round 1 setup (`n8n/airtable_setup.md`): email_id and subject are Long text (not single line) and language is a Single select (de, en). These are changes made in Airtable; the workflow maps by name, so it works with both.
**Workflows (2):** **Spreekorb Email Workbench** (`spreekorb_email_workbench.json`; the export carries this name since 30 Nov 2026, open point closed in R2-04) holds the how-to upload (R2-03), the Email Workbench (R2-04) and the business review (R2-05). **Spreekorb Error Handler** (`spreekorb_error_handler.json`) logs failed runs. There is no separate business review export (Ayhan's call, see R2-05).

**No agent names or IDs.** No field stores who handled an email. Results are reported per department (team level), minimum group of 5. Free-text fields (reviewer_note, edit_prompts, final_reply, guide_why, resolution_note) must not contain names or IDs of people.

### Safeguards (works council, GDPR)
- **Purpose:** locked_at, decided_at, handling_seconds, edit_count, edit_prompts and reviewer_note are stored per email, not per person. They are used only for aggregated department reporting (Notion, minimum 5 decided emails per scope; enforcement deferred to GTM, Ayhan 30 Nov 2026, see Business review (R2-05)). Never for ranking, appraisal or monitoring of individual agents.
- **Access:** the raw Airtable rows are visible to the admin only. Business leads see only the Notion aggregates. No agent-facing view shows handling_seconds per row.
- **Free text:** the no-names rule is a rule, not a technical block; the admin spot-checks free-text fields and removes names or customer data.
- **Retention:** raw timing fields and free text are kept only as long as needed for the department reviews; the period is to be agreed with the works council and the data protection officer (R2-12), not set here.
- **Works council:** to be informed and consulted before any real rollout (BetrVG section 87(1) no. 6). This setup is prepared for works council review; it is not a claim of compliance.

### Review queue
"Seed CSV" = import of `n8n/round2/queue_seed.csv` (60 synthetic emails, status New, source queue, no AI fields). The other names are the Airtable nodes in **Spreekorb Email Workbench**.

| Field | Type | Written by | Purpose |
|---|---|---|---|
| `email_id` | Long text (primary field) | Seed CSV; Create Pasted Email (P-<execution id>) | Synthetic email id (S01 to S60), for tracing |
| `subject` | Long text | Seed CSV; Create Pasted Email | Email subject |
| `body` | Long text | Seed CSV; Create Pasted Email | Email text |
| `language` | Single select: de, en | Seed CSV | Language of the email (pasted rows: see ai_language) |
| `department` | Single select: Customer Service, Returns and Exchanges, Billing and Payments, Product Support | Seed CSV (= queue_intended); Create Pasted Email (department picked in the app) | Which department queue the email is in |
| `source` | Single select: queue, pasted | Seed CSV (queue); Create Pasted Email (pasted) | Tab 1 queue or tab 2 pasted email |
| `status` | Single select (see status flow) | Seed CSV (New); Lock Email, Create Pasted Email (In progress); Mark Skipped (Skipped); Save Decision (Approved, Edited, Rejected); Ayhan by hand (Dismissed, Round 1 rows) | Human-in-the-loop state |
| `created` | Created time | Airtable | When the row was created |
| `locked_at` | Date with time (GMT) | Lock Email; Create Pasted Email | Email opened in the Workbench; lock ends after 30 minutes |
| `ai_language` | Single line text | Save Draft | Language the AI detected; the draft uses it |
| `ai_queue` | Single line text | Save Draft | AI queue suggestion |
| `ai_priority` | Single line text | Save Draft | AI priority suggestion |
| `ai_reason` | Long text | Save Draft | One-line reason (transparency) |
| `draft_reply` | Long text | Save Draft | AI draft, never sent automatically |
| `policy_sections` | Single line text | Save Draft | Policy sections the draft relies on |
| `quality_flags` | Long text | Save Draft | Automatic checks on the draft, shown to the agent |
| `model` | Single line text | Save Draft | Model and prompt version (gpt-4o-mini, prompt v5) |
| `processed_at` | Single line text | Save Draft; Mark Skipped | ISO time of the AI run |
| `guide_steps` | Long text | Save Guide | How-to steps from the department PDF (Pinecone + Cohere rerank) |
| `guide_links` | Long text | Save Guide | Internal ops links for the agent only, never in a customer reply |
| `guide_sources` | Single line text | Save Guide | Procedure ids the guide comes from |
| `guide_score` | Number (3 decimals) | Save Guide | Rerank score of the chosen procedure |
| `edit_count` | Number (integer) | Log Edit | How many edit prompts were used |
| `edit_prompts` | Long text | Log Edit | The edit prompts, e.g. "Make it warmer and shorter" |
| `edited` | Checkbox | Save Decision | Final text differs from the draft |
| `final_reply` | Long text | Save Decision | Text the agent would send (empty on Reject) |
| `reviewer_note` | Long text | Save Decision | Why edited or rejected (no names) |
| `guide_useful` | Single line text | Save Decision | Yes / No, optional |
| `guide_why` | Long text | Save Decision | Short reason for guide_useful, optional (no names) |
| `decided_at` | Date with time (GMT) | Save Decision | Time of Approve, Save after edit or Reject |
| `handling_seconds` | Number (integer) | Save Decision | decided_at minus locked_at, department level |

The seed holds all 60 synthetic emails, tuning and held-out. Tuning (e.g. the Pick Procedure threshold) uses only emails with split = tuning in `data/processed/spreekorb_emails_60.csv` (look up by email_id). Workbench results on held-out emails are not reported as held-out test results if they were used for tuning.

Round 1 rows (R1-04) have no department, so the queue never picks them. Their old status options (Pending review, Skipped: empty email) stay in the field for those rows only. On 30 Nov 2026 Ayhan set these 11 rows to **Dismissed**: kept for history, excluded from the queue and from the business review.

### Status flow
New > In progress > Approved / Edited / Rejected / Skipped. Dismissed: Round 1 rows only, set by hand

| Status | Set by | When |
|---|---|---|
| New | Seed CSV import | Email waits in its department queue (source queue) |
| In progress | Lock Email (queue); Create Pasted Email (pasted) | Email is open in the Workbench, locked_at set. After 30 minutes without a decision Find Queue Emails can pick it again |
| Approved | Save Decision | Draft accepted unchanged (no edit prompt, same text) |
| Edited | Save Decision | Text changed by hand or by an edit prompt (edited = true) |
| Rejected | Save Decision | Draft rejected; final_reply stays empty |
| Skipped | Mark Skipped | Email has no text: no draft, no AI cost |
| Dismissed | Ayhan, by hand (30 Nov 2026) | The 11 Round 1 rows (R1-04): kept for history, excluded from the queue and from the business review. Find Queue Emails takes only New or In progress; Get Emails leaves Dismissed out |

### Errors
Written by **Spreekorb Error Handler** (Error Trigger > Log Error in Airtable) when a Workbench run fails. Read by the admin only.

| Field | Type | Written by | Purpose |
|---|---|---|---|
| `execution_id` | Single line text (primary field) | Log Error in Airtable | n8n execution that failed |
| `created_at` | Date with time | Log Error in Airtable | When it failed |
| `workflow` | Single line text | Log Error in Airtable | Workflow name |
| `node` | Single line text | Log Error in Airtable | Node that failed |
| `error_message` | Long text | Log Error in Airtable | Short error message, cut to 300 characters; should hold no email content (an LLM error text can quote it, the admin checks) |
| `reference_code` | Single line text | Log Error in Airtable | Code shown to the agent in the app |
| `execution_url` | Single line text | Log Error in Airtable | Link to the execution in n8n (admin only) |
| `resolved` | Checkbox | Log Error in Airtable (false); admin ticks it | Fixed or not |
| `resolution_note` | Long text | Admin, by hand | What was done (no names) |

Tested 1 Dec 2026: 9 failures logged during deliberate failure tests (6 deliberate, 3 Cohere HTTP 429 during the tests), see `evidence/error_test.md`.

## How-to upload (R2-03)

Admin part of **Spreekorb Email Workbench**, on its own form trigger. It loads the 4 how-to PDFs (`knowledgebase/05` to `08`, invented for the case study) into Pinecone once. The email main line only reads them (Search How-to); it never writes to Pinecone.

| # | Node | Type | What it does |
|---|---|---|---|
| 1 | Upload How-to PDFs | n8n Form trigger | Admin uploads all 4 how-to PDFs at once (file field, .pdf only). Answers "How-to PDFs loaded into Pinecone." |
| 2 | One Item per PDF | Code | One item per uploaded file; stops with an error when no PDF arrived |
| 3 | Extract PDF Text | Extract from File (PDF) | Text of each PDF |
| 4 | Chunk by Procedure | Code | One chunk per procedure. Splits at the procedure headings in a fixed order (CS-01 to CS-08, RE-01 to RE-06, BP-01 to BP-06, PS-01 to PS-06), drops footer and page lines, starts each chunk with `[procedure_id · department · title]`. Stops with an error when a file name does not start with 05 to 08 or a PDF does not hold all its procedures |
| 5 | Store in Pinecone | Pinecone Vector Store (insert) | Index `spreekorb-howto`, namespace `howto`, Clear Namespace on (a re-run replaces the whole library) |
| 6 | OpenAI Embeddings (upload) | Embeddings (sub-node) | 1536 dimensions, same as Search How-to |
| 7 | Procedure Loader | Default Data Loader (sub-node) | Metadata per chunk: procedure_id, department, title, source_pdf |
| 8 | Text Splitter | Recursive character splitter (sub-node) | Chunk size 2000; the longest procedure has about 1321 characters, so each procedure stays one record |

- **Result:** 26 records, one per procedure in `knowledgebase/howto_index.csv` (CS 8, RE 6, BP 6, PS 6), each with the metadata procedure_id, department, title and source_pdf.
- **Runs once, not per email:** the form is not connected to the main line (no path from App Queue Intake, App Paste Intake or n8n Form (test) leads to Store in Pinecone). A re-run clears namespace `howto` and loads it again, so there are never duplicates. Re-run only when a how-to PDF changes.
- **Keys:** the OpenAI and Pinecone credentials are selected in n8n by name; no key in the export or in this repo.
- **Checked live:** retrieval works. The smoke and stress tests found 9 different procedures (BP-01, CS-01, CS-02, CS-06, CS-07, PS-01, PS-06, RE-01, RE-02; `evidence/workbench_smoke_test.csv`, `evidence/stress_test_results.csv`). The record count in Pinecone (26) is a manual check in the Pinecone console (index spreekorb-howto, namespace howto).

## Email Workbench (R2-04)

UC1 agent workbench. The Gradio app (tabs **Email queue** and **Write or paste**) only calls webhooks; n8n does all the work. One email per call, one Airtable row per email. Nothing is ever sent to a customer: the agent decides.
Every webhook uses header auth (header `X-Spreekorb-Secret`; the value lives in n8n and in the app's env file, never in this repo).

### Intakes
| Intake | Nodes | What happens |
|---|---|---|
| `/queue` (tab Email queue) | App Queue Intake > Find Queue Emails > Email Found? > Lock Email | Oldest row of the department with status New, or In progress with locked_at older than 30 minutes. Lock Email sets In progress and locked_at. Rows with status Dismissed (Round 1) are never picked. No row: Return Empty Queue (`empty_queue: true`) |
| `/paste` (tab Write or paste) | App Paste Intake > Create Pasted Email | New row: email_id P-<execution id>, source pasted, status In progress, locked_at now. Subject max 300, body max 6,000 characters, department only one of the 4 names |
| n8n Form (test) | n8n Form (test) > Form to Request > Create Pasted Email | Same as `/paste`, for tests without the app. No header auth: deactivate before real use |

### Main line: email > draft > guide > one response
Nodes in flow order; all three intakes join at Draft Saved?.

| # | Node | Type | What it does |
|---|---|---|---|
| 1 | Draft Saved? | If | Row already has a draft_reply: straight to Guide Saved? (reuse, no LLM call) |
| 2 | Has Email Text? | If | Empty body: Mark Skipped (status Skipped) > Return Skipped. No draft, no AI cost |
| 3 | Triage + Draft | LLM chain + OpenAI gpt-4o-mini (draft), temperature 0.2 + Draft Output (structured) | Prompt v5: language, queue, priority, reason, draft_reply, policy_sections. System prompt = `n8n/triage_prompt.md` with `knowledgebase/kb_compiled.md` (policy PDFs 01 to 03), unchanged |
| 4 | Draft Checks | Code | quality_flags in code: length 40 to 120 words (40 to 80 when the reason starts with "Escalate to"), sign-off, em dash, banned phrases, placeholders ("Fill in before sending") |
| 5 | Save Draft | Airtable update | ai_language, ai_queue, ai_priority, ai_reason, draft_reply, policy_sections, quality_flags, model "gpt-4o-mini, prompt v5", processed_at |
| 6 | Guide Saved? | If | Row already has guide_steps: straight to the response (reuse, no embedding, rerank or LLM call) |
| 7 | Search How-to | Pinecone Vector Store (load) + OpenAI Embeddings (search) | Top 8 from index `spreekorb-howto`, namespace `howto`. Query = ai_queue + ai_reason + subject + first 1,200 characters of the draft |
| 8 | Collect Candidates | Aggregate | Texts and metadata of the 8 hits in one item |
| 9 | Cohere Rerank | HTTP Request (Cohere rerank-v3.5) | Reranks the hits with the same query, top 3 |
| 10 | Pick Procedure | Code | Best reranked procedure; found = score >= THRESHOLD (0.55) |
| 11 | Procedure Found? | If | Yes: Write Guide. No: No Match |
| 12 | Write Guide | LLM chain + OpenAI gpt-4o-mini (guide), temperature 0.3 + Guide Output (structured) | At most 6 agent steps from the retrieved procedure only (never customer steps, never steps copied from the draft), plus why, check_draft, escalate |
| 13 | Check Links | Code | Link allowlist: a link stays only if it is in the retrieved procedure text, otherwise it is removed and noted. The code writes the guide text |
| 14 | No Match | Set | "No matching procedure. Ask your team lead before you act." with best match and score, no links |
| 15 | Save Guide | Airtable update | guide_steps, guide_links, guide_sources, guide_score |
| 16 | Return Email, Draft and Guide | Respond to Webhook | The one response: record_id, email, AI fields, draft, quality_flags, guide (plus a text version for the test form) |

Early answers: Return Empty Queue (no email in the queue) and Return Skipped (empty email). Otherwise there is exactly one response: Return Email, Draft and Guide.

### After the response: Edit and Save (own webhooks)
The app unlocks the buttons only after the response; both calls need its record_id.

| Webhook | Nodes | What happens |
|---|---|---|
| `/rewrite` (Edit, repeatable) | App Rewrite > Normalize Rewrite > Get Email (rewrite) > Rewrite Draft > Rewrite Checks > Log Edit > Return Rewrite | Tone and wording only (gpt-4o-mini, temperature 0.3). Facts, placeholders, language and sign-off stay; a forbidden request (promise, amount, guarantee, new fact) is not applied and is named. Same code checks as the draft. edit_count + 1, edit_prompts logged with the time. The guide is never changed |
| `/save` (Approve, Save after edit, Reject) | App Save > Normalize Save > Get Email (save) > Decide Status > Save Decision > Return Saved | Rejected; Edited when an edit prompt was used or the text changed; otherwise Approved. final_reply stays empty on Reject. handling_seconds = decided_at minus locked_at (per email, department level, no person). Guide feedback optional |

### Checks (in code, no AI grading)
- **Draft and rewrite:** Draft Checks and Rewrite Checks run the same function: length, sign-off, em dash, banned phrases, placeholders. The flags are shown to the agent, never fixed silently.
- **Links:** Check Links keeps a link only if it is in the retrieved procedure (allowlist); the guide text is built in code. Internal ops links (ops.spreekorb.example) appear only in the guide for the agent. The draft and rewrite prompts contain none, so they never reach a customer reply.
- **Threshold:** below 0.55 the guide says "No matching procedure. Ask your team lead before you act." (No Match, no links).
- **Reuse:** Draft Saved? and Guide Saved? skip the LLM, embedding and rerank calls when the row already has a draft or a guide (no double cost; the same text after a failed run).
- **Lock release:** Find Queue Emails picks an In progress row again when `IS_BEFORE({locked_at}, DATEADD(NOW(), -30, 'minutes'))`.
- **Inputs:** department allowlist, length limits, record_id cleaned to letters and digits, decision only approve or reject, guide_useful only Yes or No.
- **Errors:** workflow setting Error workflow = **Spreekorb Error Handler** (Any Assigned Workflow Error > Keep Minimal Error Context > Log Error in Airtable). The error message is cut to 300 characters; the agent sees the reference code SPK-ERR-<execution id>.
- **Node names:** no node name ends in a digit (no "1" copies).

### Pick Procedure threshold: 0.55 (provisional)
Ayhan raised THRESHOLD from 0.25 to 0.55 after the stress test on 30 Nov 2026. Evidence: `evidence/workbench_smoke_test.csv`, `evidence/hard_emails.csv`, `evidence/stress_test_results.csv`; n = 12 runs (T1, T2, T3, T4, H1, H2, H3, H4, H5, H6, H7, H8; T1b is a re-run of T1 and is not counted).

| | Case | Rerank score |
|---|---|---|
| Off-topic, no procedure expected | H5 (partnership request), best match CS-01 | 0.503 |
| Lowest correct match | H4 (PS-01) | 0.615 |
| Highest correct match | T4 (CS-06) | 0.875 |

- At 0.25, H5 passed with 0.503 and the guide invented 2 steps without links (stress test note).
- 0.55 lies between 0.503 and 0.615: H5 now gets "No matching procedure", and all 11 correct matches stay above it.
- Provisional: 12 runs and one off-topic case. Rerank scores move with the query (the draft is part of it). Re-check with the R2-07 evidence before a rollout.

### Safety net finding (stress test)
In H6 and H7 the prompt v5 draft did not escalate, but the guide did:
- **H6** (safety): the guide picked PS-06 (score 0.675). Stress test note: "Draft does NOT escalate and gives safety advice (stop using it) + refund hint: guardrail breach. The guide (PS-06: holding reply only, team lead now) catches it."
- **H7** (legal + status): the guide picked CS-07 (score 0.635). Stress test note: "Draft does NOT escalate, promises an update by Friday and a parcel status. The guide (CS-07: legal team, holding reply only) catches it."

The guide is a second safety net next to the draft; the agent still decides. The draft fix belongs to prompt v6 (GTM next sprint; v5 stays frozen, decision D5). Hard set: AI queue right in 6 of 8 cases.

### Data flows to third parties (whole workflow)
Synthetic data only today. Before real use: data processing agreement, hosting region and transfer basis per service (R2-12).

| Service | What it receives |
|---|---|
| OpenAI (gpt-4o-mini, embeddings) | Email subject and body, the draft (Triage + Draft, Write Guide, Rewrite Draft); the agent's edit instruction; for the review: aggregates and agent notes; embedding text for search and upload |
| Cohere (rerank) | Search query (AI queue, reason, subject, first 1,200 characters of the draft) and the 8 candidate procedure texts |
| Pinecone | How-to procedure texts and their embeddings (no email data); search vectors |
| Airtable | The full Review queue row (email, AI fields, decision, timing per email) and the Errors table |
| Notion | The review: department aggregates, AI themes and recommendations |
| QuickChart | Chart URLs with counts and procedure labels only |

The app labels every draft "AI draft, a person decides. Nothing is sent automatically." (`app/app.py`); a reply leaves Spreekorb only as the agent's own text. AI Act risk class and transparency duties are to be confirmed in R2-11 and R2-12; this document makes no claim of compliance.

### Open points (Ayhan)
- Header auth: App Paste Intake uses "X-Spreekorb-Secret"; the other webhooks use "Spreekorb webhook secret". Both credentials must hold the same header name and value, or select one credential in all webhooks.
- The export holds the Airtable base and table ids and the Notion database id (no keys). Decide before submission whether the export stays in the repo as it is (Round 1: the live export was removed, R1-07).
- Pick Procedure still has the old code comment "Starting value: calibrate on the 10 seed emails"; the value 0.55 is the decision.
- The two n8n test forms (n8n Form (test), n8n Form (review test)) have no header auth and call OpenAI and Notion: deactivate them when the tests are done.
- Later (R2-07): a code check that the draft and final_reply contain no ops.spreekorb.example link (today only the prompts keep it out).

## Business review (R2-05)

UC2: a department review one-pager for business leads. It lives in **Spreekorb Email Workbench** (Ayhan's call). There is no separate `spreekorb_business_review.json`: spec deviation from `specs/R2-05_business_review.md`.

### Inputs
- `/review` from the app tab **Business review** (header auth), body `{"scope": ...}`; or **n8n Form (review test)** > Review Form to Request (test only, no header auth: deactivate before real use).
- Normalize Review: scope is one of the 4 departments or All; anything else becomes All.
- Get Emails: all Review queue rows of the department, or all rows with a department for All. Rows with status Dismissed are left out (export of 30 Nov 2026: the 11 Round 1 rows, kept for history). Round 1 rows (no department) never count.

### Nodes
| # | Node | Type | What it does |
|---|---|---|---|
| 1 | App Review | Webhook POST /review, header auth | From app tab Business review |
| 2 | n8n Form (review test) | n8n Form trigger | Test form with a scope dropdown, then Review Form to Request |
| 3 | Review Form to Request | Set | Turns the form answer into the same body as /review |
| 4 | Normalize Review | Set | Scope allowlist: one of the 4 departments or All |
| 5 | Get Emails | Airtable search | Review queue rows of the scope, without status Dismissed |
| 6 | Aggregate Report | Code | All KPIs, top reasons, priority mix, escalations, by department, chart URLs (counts only), short agent texts |
| 7 | Write Insights | LLM chain + OpenAI gpt-4o-mini (insights), temperature 0.3 + Insights Output (structured) | Summary, edit themes, guide themes, 3 recommendations, from aggregates and agent notes only |
| 8 | Build Report | Code | Notion properties and page blocks, the same one-pager as markdown; at most 3 recommendations |
| 9 | Create Notion Page | HTTP Request (Notion API, POST /v1/pages) | New row in the database Spreekorb department reviews (database id in the node, not in this repo) |
| 10 | Return Report | Respond to Webhook | scope, title, notion_url, report_markdown, kpis |

### KPIs (all computed in code, never by the LLM)
| KPI | How | Label |
|---|---|---|
| Emails total | Rows in scope (Dismissed excluded) | measured (count) |
| Pending | Status New or In progress | measured |
| Finished | Approved + Edited + Rejected (decided); Skipped is counted separately | measured |
| Approved %, Edited %, Rejected % | Share of finished, 1 decimal | measured |
| Avg edits | edit_count per finished row | measured |
| AI handling time | Mean handling_seconds of finished rows, in minutes | measured (per email, department level) |
| Minutes saved (measured) | (Approved + Edited) x (MANUAL_MIN 15 minus AI handling time) | handling time measured; MANUAL_MIN 15 min is an estimate (R1-06, `cost_estimation/cost_analysis.md`) |
| Minutes saved (scenario) | (Approved + Edited) x SCENARIO_SAVED 10 | estimate (R1-06 main case: 15 minus 5 min; conservative case 2.1 min) |
| Guide useful % | Yes of all Yes and No answers | measured (optional agent feedback) |
| Top contact reasons | Procedure the guide used (guide_sources), top 8; "No matching procedure" counted | measured |
| Priority mix | ai_priority counts | AI suggestion |
| Escalations | ai_reason starts with "Escalate to" | AI suggestion; under-counts when the draft misses an escalation (H6, H7 in R2-04) |

The Data note on every page names the labels: manual minutes = estimate, AI handling time = measured, scenario = R1-06 main case.

### Insights (LLM: aggregates and agent notes, never the customer email)
Write Insights gets only the KPIs, top reasons, priority mix, escalations, the by-department numbers, the agents' edit instructions and reviewer notes (max 40 lines, 160 characters each) and the guide feedback (max 25 lines). Never the customer email, subject, draft or final reply. The agent notes are free text: the no-names rule is a rule, not a technical block, so a name typed by an agent would reach OpenAI and the themes. Option for Ayhan in n8n: remove names and email addresses by code before the LLM call; the app can show "no names" next to the note fields. It returns a 2-sentence summary, up to 3 "What agents changed" themes (learning loop), up to 3 guide themes and exactly 3 recommendations, each tied to a number or theme. Rules: use only the numbers given, never name people. The page says the recommendations are AI-written and a person decides.

### Notion page
One row per run in the database **Spreekorb department reviews** (`n8n/round2/notion_setup.md`): the properties plus a one-pager (data note, summary, 4 KPI tiles, status chart, top reasons chart, priority chart and escalations, by-department table for All, guide value, What agents changed, 3 recommendations, method line). Create Notion Page posts to the Notion API (`/v1/pages`); Return Report gives the app the page URL (`notion_url`) and the same one-pager as markdown.
Charts are QuickChart images: the chart URL (counts and procedure labels only, no email text, no person) goes to quickchart.io, an external service (note for R2-12).
Live: on 30 Nov 2026 the flow wrote three review pages (Customer Service, Returns and Exchanges, All), seen in Notion.

### Access and minimum group
- **Business leads only:** the Notion database is shared with business leads and the integration only (`notion_setup.md` step 9, manual). `/review` has header auth. The Business review tab needs the shared password (`REVIEW_PASSWORD`, R2-06, 30 Nov 2026); the other tabs have no login yet (`app/mvp_documentation.md`). The login for all tabs (Gradio auth or SSO) is part of the GTM plan (R2-13, D9), before real use.
- **Department level only:** no field holds an agent name or ID; the review shows departments, never people. Timing is stored per email (handling_seconds, locked_at, decided_at); in a scope with very few decided emails or a very small team an average can still point to one person, so such scopes must not be reported once real data is used (minimum group below, deferred to GTM; works council agreement and retention in R2-12). Never used for ranking, appraisal or monitoring of individual agents.
- **Minimum group of 5: deferred to GTM** (Ayhan's decision, 30 Nov 2026: too much for the POC and the MVP). `notion_setup.md` describes the rule: with fewer than 5 decided emails in a scope, the percent columns, Avg edits and both Minutes columns stay empty and the Data note says "fewer than 5 decided emails: figures suppressed". The POC/MVP export does not do this. Seen in Notion on 30 Nov 2026: the Returns and Exchanges review shows 0 % approved, edited and rejected and three recommendations with 0 decided emails. Acceptable only while the data is synthetic: the rule must be in the n8n flow before real agent data is used (works council, AGENTS.md). GTM task: in Aggregate Report empty these values when finished < 5 (also per row of the By department table), write the suppression text into the Data note, and give no recommendation on suppressed figures.

### Differences to notion_setup.md (R2-02, not changed here)
- Percent columns: the code sends 0 to 100 (85.0 for 85 %); `notion_setup.md` says a fraction (0.85). If the Notion columns use the Percent format, 85.0 shows as 8,500 %. Use one scale in both places.
- Finished: the code counts decided rows (Approved + Edited + Rejected); `notion_setup.md` also counts Skipped.
