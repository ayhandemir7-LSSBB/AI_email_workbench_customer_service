# POC documentation (Round 1, kept as it is)

Spreekorb is an invented company. Synthetic emails only.

**What the POC does.** The Round 1 n8n workflow (`n8n/workflow.json`, documented in `n8n/workflow_documentation.md`) picks up each new email from the Airtable table Review queue, lets gpt-4o-mini (prompt v5, `n8n/triage_prompt.md`) suggest a queue, a priority and a one-line reason and write a reply draft, and saves the draft for a person to approve, edit or reject. Nothing is sent automatically. Prompt v5 was evaluated in LangSmith on 20 held-out synthetic emails (`langsmith/monitoring_note.md`: queue 85%, priority within one level 95%, about 2.2 s per draft).

**How the MVP grows from it.** The MVP keeps prompt v5 unchanged and turns the batch POC into an agent workbench: a Gradio app calls n8n webhooks for one email at a time, adds a step-by-step how-to guide from the department PDFs (Pinecone + Cohere rerank), lets the agent approve, edit by prompt or reject, logs every decision in Airtable and adds a department review in Notion for business leads (`app/mvp_documentation.md`).

```mermaid
flowchart LR
  P["Round 1 POC<br>batch: email in Airtable<br>AI draft, person reviews"] --> M["Round 2 MVP<br>one email at a time in an app<br>draft + how-to guide<br>approve, edit or reject<br>department review"]
```

The use case did not change after Round 1 (KEEP, `feedback/round1_decision.md`), so no new POC was built. The Round 1 workflow stays inactive.
