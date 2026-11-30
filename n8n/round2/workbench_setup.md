# Spreekorb Email Workbench: n8n setup (Round 2)

| Workflow | File | Trigger |
|---|---|---|
| Spreekorb Email Workbench (UC1) | `spreekorb_email_workbench.json` | One workflow, two parts. Main flow, Fix My Process style: intakes `/queue` (tab 1), `/paste` (tab 2) and the **n8n Form (test)** feed one main line (email > draft > guide > one response); then `/rewrite` (Edit) and `/save` (Approve, Save after edit, Reject). Admin part: form **Upload How-to PDFs** (run once, 26 chunks to Pinecone), not part of the main line |
| Spreekorb Error Handler | `spreekorb_error_handler.json` | Error Trigger, logs to Airtable Errors |
| Spreekorb Business Review (UC2) | follows | |

Prompt v5 in the Workbench is copied unchanged from the Round 1 workflow. Synthetic data only.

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

## 3. n8n credentials
- New Header Auth credential **Spreekorb webhook secret**: same header name as in Fix My Process, a new random value. Gradio sends this header.
- OpenAI, Pinecone, Cohere (Fix My Process) and Airtable account 5 are referenced by id and link automatically on this instance. If a node shows a red credential, select it again.

## 4. Import
1. `spreekorb_error_handler.json`: select the Airtable credential, save.
2. `spreekorb_email_workbench.json` (main flow and Upload How-to PDFs form in one file): in the 4 webhooks (App Queue Intake, App Paste Intake, App Rewrite, App Save) select **Spreekorb webhook secret**.
3. In the Workbench: Workflow settings > Error workflow: **Spreekorb Error Handler**. Save and publish.

## 5. Load the how-to PDFs (once)
In the Workbench workflow, open the production URL of the form **Upload How-to PDFs**, select the 4 PDFs (05 to 08), submit. Expect "How-to PDFs loaded into Pinecone" and 26 records in namespace `howto`.
If the very first upload fails with "namespace not found", switch off Clear Namespace in Store in Pinecone for that run, then switch it on again.

## 6. Test
**Without Gradio:** open the production URL of **n8n Form (test)** in the Workbench, pick a department, paste a synthetic email, submit. The form shows the queue, the draft, the checks and the guide; the row is saved in Airtable like a pasted email (source pasted). Remove or deactivate the form before real use.

**With curl** (replace host, header name and secret):
```
N8N=https://<n8n>/webhook
H1="<Header-Name>: <secret>"; H2="Content-Type: application/json"
# tab 1: next email of the department > one response with email, draft and guide
curl -X POST $N8N/queue -H "$H1" -H "$H2" -d '{"department":"Customer Service"}'
# tab 2: pasted email > same main line, same response
curl -X POST $N8N/paste -H "$H1" -H "$H2" -d '{"department":"Billing and Payments","subject":"...","body":"..."}'
# after the guide is shown
curl -X POST $N8N/rewrite -H "$H1" -H "$H2" -d '{"record_id":"rec...","instruction":"Make it warmer and shorter","current_draft":"..."}'
curl -X POST $N8N/save -H "$H1" -H "$H2" -d '{"record_id":"rec...","decision":"approve","final_reply":"...","guide_useful":"Yes","guide_why":"Clear steps"}'
```
- Reject: `"decision":"reject"` on /save (final_reply is not stored); Gradio then calls /queue for the next email.
- Empty queue returns `empty_queue: true`. An email that failed midway is released after 30 minutes; when it comes back, its saved draft and guide are reused.

## Tuning after the first runs
- `Pick Procedure` THRESHOLD = 0.25 is a starting value: run the 10 seed emails, note the scores, set the final value.
- A row that already has a draft or guide reuses it (no new LLM, embedding or Cohere call).
