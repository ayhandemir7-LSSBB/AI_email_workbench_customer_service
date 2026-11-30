# Spreekorb Email Workbench: n8n setup (Round 2)

Two workflows. Details per part: `n8n/round2/workflow_documentation.md`.

| Workflow | File | What it holds |
|---|---|---|
| Spreekorb Email Workbench | `spreekorb_email_workbench.json` | One workflow, three parts. **How-to upload** (R2-03): admin form Upload How-to PDFs, run once, 26 chunks to Pinecone. **Email Workbench** (R2-04, UC1): intakes `/queue`, `/paste` and the n8n Form (test) feed one main line (email > draft > guide > one response); then `/rewrite` (Edit) and `/save` (Approve, Save after edit, Reject). **Business review** (R2-05, UC2): `/review` and the n8n Form (review test) write one Notion page per scope |
| Spreekorb Error Handler | `spreekorb_error_handler.json` | Error Trigger, logs failed runs to Airtable Errors |

Prompt v5 in the Workbench is copied unchanged from the Round 1 workflow. Synthetic data only.

## App (Gradio, `app/app.py`)
| Tab | Webhooks |
|---|---|
| Email queue | `/queue`, then `/rewrite` (Edit) and `/save` (Approve, Save after edit, Reject) |
| Write or paste | `/paste`, then `/rewrite` and `/save` |
| Business review | `/review` (meant for business leads; the app has no login yet, so this is not enforced) |

The app reads two environment variables (local: the project env file, git-ignored; on Render: the service's environment settings). Names only here, values never in the repo:
- `N8N_WEBHOOK_BASE_URL`: the production webhook base of the n8n instance, `https://<n8n>/webhook` (the app adds `/queue`, `/paste`, `/rewrite`, `/save`, `/review`).
- `N8N_WEBHOOK_SECRET`: the value of the header auth credential. The app sends it in the header `X-Spreekorb-Secret`.

## 1. Pinecone
Create a serverless index `spreekorb-howto`: dimension 1536, metric cosine. Namespace `howto` is created on upload.

## 2. Airtable (base Spreekorb Email Triage, table Review queue)
Add these fields (exact lower-case names):

| Field | Type |
|---|---|
| department | Single select: Customer Service, Returns and Exchanges, Billing and Payments, Product Support |
| source | Single select: queue, pasted |
| locked_at, decided_at | Date with time (GMT) |
| quality_flags, edit_prompts, guide_steps, guide_links, guide_why | Long text |
| edited | Checkbox |
| edit_count, handling_seconds | Number (integer) |
| guide_score | Number (3 decimals) |
| guide_sources, guide_useful | Single line text |

Add status options: In progress, Skipped. Round 1 rows have no department, so the queue never picks them.
Create a table **Errors**: execution_id, workflow, node, reference_code, execution_url (single line text), created_at (date with time), error_message, resolution_note (long text), resolved (checkbox).

Status option **Dismissed**: set by hand on the 11 Round 1 rows (Ayhan, 30 Nov 2026); kept for history, excluded from the queue and from the business review.

## 3. n8n credentials
- Header Auth credential **Spreekorb webhook secret**: header name `X-Spreekorb-Secret`, a new random value (the same value as `N8N_WEBHOOK_SECRET`). Gradio sends this header.
- OpenAI, Pinecone, Cohere (Fix My Process), Airtable account 5 and the Notion credential (integration **Spreekorb n8n**, `notion_setup.md` steps 5 and 6) are referenced by id and link automatically on this instance. If a node shows a red credential, select it again.

## 4. Import
1. `spreekorb_error_handler.json`: select the Airtable credential and the Errors table, save.
2. `spreekorb_email_workbench.json` (all three parts in one file): in the 5 webhooks (App Queue Intake, App Paste Intake, App Rewrite, App Save, App Review) select **Spreekorb webhook secret**.
3. Airtable nodes: base Spreekorb Email Triage, table Review queue (the ids stay in n8n). Build Report: set `NOTION_DB` to the id of the database **Spreekorb department reviews** (from its link, `notion_setup.md` step 8). Create Notion Page: select the Notion credential.
4. Workflow settings > Error workflow: **Spreekorb Error Handler**. Save and publish.

## 5. Load the how-to PDFs (once)
In the Workbench workflow, open the production URL of the form **Upload How-to PDFs**, select the 4 PDFs (05 to 08), submit. Expect "How-to PDFs loaded into Pinecone" and 26 records in namespace `howto`.
If the very first upload fails with "namespace not found", switch off Clear Namespace in Store in Pinecone for that run, then switch it on again.

## 6. Test
**Without Gradio:** open the production URL of **n8n Form (test)** in the Workbench, pick a department, paste a synthetic email, submit. The form shows the queue, the draft, the checks and the guide; the row is saved in Airtable like a pasted email (source pasted). For the business review open **n8n Form (review test)**, pick a scope, submit: the form shows the title and the Notion link. Deactivate both test forms before real use.

**With curl** (replace host and secret):
```
N8N=https://<n8n>/webhook
H1="X-Spreekorb-Secret: <secret>"; H2="Content-Type: application/json"
# tab Email queue: next email of the department > one response with email, draft and guide
curl -X POST $N8N/queue -H "$H1" -H "$H2" -d '{"department":"Customer Service"}'
# tab Write or paste: pasted email > same main line, same response
curl -X POST $N8N/paste -H "$H1" -H "$H2" -d '{"department":"Billing and Payments","subject":"...","body":"..."}'
# after the guide is shown
curl -X POST $N8N/rewrite -H "$H1" -H "$H2" -d '{"record_id":"rec...","instruction":"Make it warmer and shorter","current_draft":"..."}'
curl -X POST $N8N/save -H "$H1" -H "$H2" -d '{"record_id":"rec...","decision":"approve","final_reply":"...","guide_useful":"Yes","guide_why":"Clear steps"}'
# tab Business review (meant for business leads): one department or All > Notion page + one-pager
curl -X POST $N8N/review -H "$H1" -H "$H2" -d '{"scope":"All"}'
```
- Reject: `"decision":"reject"` on /save (final_reply is not stored); Gradio then calls /queue for the next email.
- Empty queue returns `empty_queue: true`. An email that failed midway is released after 30 minutes; when it comes back, its saved draft and guide are reused.

## Tuning
- `Pick Procedure` THRESHOLD = 0.55 (Ayhan, 30 Nov 2026, after the stress test; it was 0.25). Provisional, n = 12 runs; numbers and rationale in `workflow_documentation.md`, section Email Workbench (R2-04).
- A row that already has a draft or guide reuses it (no new LLM, embedding or Cohere call).
