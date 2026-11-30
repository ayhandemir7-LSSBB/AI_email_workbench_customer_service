# n8n Round 2 workflow documentation: Spreekorb Email Workbench

Setup steps: `n8n/round2/workbench_setup.md`. Synthetic data only. This file is built per card: R2-02 Airtable (below); the how-to upload (R2-03) and the Workbench flow (R2-04) add their own sections.

## Airtable

Base **Spreekorb Email Triage**, 2 tables: **Review queue** (one row per email) and **Errors** (one row per failed n8n run). Fields and types as built on 30 Nov 2026 (`workbench_setup.md` section 2, on top of the Round 1 fields in `n8n/airtable_setup.md`). Base and table ids stay in n8n, not in this repo.

Types were read from the live base on 30 Nov 2026. Three differ from the Round 1 setup (`n8n/airtable_setup.md`): email_id and subject are Long text (not single line) and language is a Single select (de, en). These are changes made in Airtable; the workflow maps by name, so it works with both.
The n8n export `spreekorb_email_workbench.json` still carries the workflow name "Spreekorb How-to Upload"; in this document it is called **Spreekorb Email Workbench** (open point for R2-04).

**No agent names or IDs.** No field stores who handled an email. Results are reported per department (team level), minimum group of 5. Free-text fields (reviewer_note, edit_prompts, final_reply, guide_why, resolution_note) must not contain names or IDs of people.

### Safeguards (works council, GDPR)
- **Purpose:** locked_at, decided_at, handling_seconds, edit_count, edit_prompts and reviewer_note are stored per email, not per person. They are used only for aggregated department reporting (Notion, minimum 5 decided emails per scope). Never for ranking, appraisal or monitoring of individual agents.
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
| `status` | Single select (see status flow) | Seed CSV (New); Lock Email, Create Pasted Email (In progress); Mark Skipped (Skipped); Save Decision (Approved, Edited, Rejected) | Human-in-the-loop state |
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

Round 1 rows (R1-04) have no department, so the queue never picks them. Their old status options (Pending review, Skipped: empty email) stay in the field for those rows only.

### Status flow
New > In progress > Approved / Edited / Rejected / Skipped

| Status | Set by | When |
|---|---|---|
| New | Seed CSV import | Email waits in its department queue (source queue) |
| In progress | Lock Email (queue); Create Pasted Email (pasted) | Email is open in the Workbench, locked_at set. After 30 minutes without a decision Find Queue Emails can pick it again |
| Approved | Save Decision | Draft accepted unchanged (no edit prompt, same text) |
| Edited | Save Decision | Text changed by hand or by an edit prompt (edited = true) |
| Rejected | Save Decision | Draft rejected; final_reply stays empty |
| Skipped | Mark Skipped | Email has no text: no draft, no AI cost |

### Errors
Written by **Spreekorb Error Handler** (Error Trigger > Log Error in Airtable) when a Workbench run fails. Read by the admin only.

| Field | Type | Written by | Purpose |
|---|---|---|---|
| `execution_id` | Single line text (primary field) | Log Error in Airtable | n8n execution that failed |
| `created_at` | Date with time | Log Error in Airtable | When it failed |
| `workflow` | Single line text | Log Error in Airtable | Workflow name |
| `node` | Single line text | Log Error in Airtable | Node that failed |
| `error_message` | Long text | Log Error in Airtable | Short error message, no email content |
| `reference_code` | Single line text | Log Error in Airtable | Code shown to the agent in the app |
| `execution_url` | Single line text | Log Error in Airtable | Link to the execution in n8n (admin only) |
| `resolved` | Checkbox | Log Error in Airtable (false); admin ticks it | Fixed or not |
| `resolution_note` | Long text | Admin, by hand | What was done (no names) |

