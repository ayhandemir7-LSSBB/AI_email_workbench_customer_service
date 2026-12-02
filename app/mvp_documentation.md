# MVP documentation: Spreekorb Email Workbench

Spreekorb is an invented Berlin e-commerce company. The MVP runs on synthetic emails only: never enter real customer emails or personal data.

**Live demo:** https://spreekorb-cs-workbench.onrender.com/ (free plan: open it about 2 minutes before use, the first request wakes the service).

## Demo video
- [demo/spreekorb_mvp_demo_voiced.mp4](demo/spreekorb_mvp_demo_voiced.mp4)
- 2:40, AI voice-over (ElevenLabs, synthetic voice) with captions: email queue, Edit with AI, Approve, Write or paste, Business review, Notion
- Captions also as [demo/spreekorb_mvp_demo_voiced.srt](demo/spreekorb_mvp_demo_voiced.srt)

## What the MVP does
One capability, end to end: an agent works one customer email at a time.
1. The agent takes the next email of a department (tab **Email queue**) or pastes one (tab **Write or paste**).
2. n8n returns, in one answer: the AI draft (gpt-4o-mini, prompt v5) with queue, priority, reason and code-check flags, then a step-by-step how-to guide from the department PDF, with links to the internal tools.
3. The agent decides: **Approve**, **Edit** by prompt (tone and wording only; the guide never changes) and save, or **Reject**. Optional guide feedback.
4. Every decision is logged in Airtable per email, without agent names or IDs.
5. Business leads create a department review one-pager (tab **Business review**, password), saved to Notion.

Nothing is sent to a customer automatically. Every draft carries the label "AI draft, a person decides. Nothing is sent automatically."

## Process map: one email, step by step

```mermaid
flowchart TD
  S1["1. Email arrives<br>queue or pasted"] --> S2["2. AI draft<br>queue, priority, reason<br>code checks as flags"]
  S2 --> S3["3. How-to guide<br>steps and tool links<br>from the department PDF"]
  S3 --> D{"4. Agent decides"}
  D -- "Approve" --> S5["5. Saved in Airtable<br>no agent name"]
  D -- "Edit by prompt" --> R["Draft rewritten<br>tone only, guide unchanged"] --> D
  D -- "Reject" --> S5
  S5 --> S6["6. Department review<br>for business leads<br>Notion one-pager"]

  classDef ai fill:#e8f0fe,stroke:#4a6fa5;
  classDef human fill:#fff4e5,stroke:#c77700;
  classDef store fill:#eef7ee,stroke:#3c7a3c;
  class S2,S3,R ai;
  class D human;
  class S5,S6 store;
```

Blue: AI suggests. Orange: a person decides. Green: logged and reported. The AI never sends; the agent's decision is the only way a reply leaves Spreekorb.

## Architecture

```mermaid
flowchart LR
  U[Agent / business lead<br>browser] --> A[Gradio app on Render<br>app/app.py, no business logic]
  A -- "/queue /paste /rewrite /save /review<br>header X-Spreekorb-Secret" --> W[n8n: Spreekorb Email Workbench]
  W -- "draft, guide, rewrite, insights" --> O[OpenAI gpt-4o-mini<br>+ embeddings]
  W -- "search how-to" --> P[Pinecone<br>index spreekorb-howto]
  W -- "rerank top 3" --> C[Cohere rerank]
  W -- "read / write rows" --> T[Airtable<br>Review queue]
  W -- "review page" --> N[Notion<br>department reviews]
  W -. "on failure" .-> E[n8n: Spreekorb Error Handler] --> TE[Airtable<br>Errors]
  K[Admin form: Upload How-to PDFs<br>run once] --> W
```

| Part | File | Role |
|---|---|---|
| App | `app/app.py`, `app/ui_style.py`, `app/loading.py`, `app/assets/logo.svg` | 3 tabs; every button calls one webhook and shows the answer |
| Workflow | `n8n/round2/spreekorb_email_workbench.json` | How-to upload (once), Email Workbench main line, Edit and Save, Business review |
| Error workflow | `n8n/round2/spreekorb_error_handler.json` | Logs failed runs to Airtable Errors |
| Knowledge | `n8n/triage_prompt.md` (prompt v5), `knowledgebase/01` to `03` (policy in the prompt), `knowledgebase/05` to `08` (how-to PDFs in Pinecone), `knowledgebase/09` (team guide) | What the AI may say; what the agent does |
| Details | `n8n/round2/workflow_documentation.md`, `n8n/round2/workbench_setup.md` | Every node, field and check |

## Setup (once)
Follow `n8n/round2/workbench_setup.md`. In short:
1. **Pinecone:** index `spreekorb-howto`, dense, 1536 dimensions, cosine; namespace `howto`.
2. **Airtable:** base Spreekorb Email Triage, table Review queue (fields in `n8n/round2/workflow_documentation.md`) and table Errors; import `n8n/round2/queue_seed.csv` (60 synthetic emails, status New).
3. **Notion:** database Spreekorb department reviews (`n8n/round2/notion_setup.md`), shared with the n8n integration and business leads only.
4. **n8n credentials** (keys live only in n8n): OpenAI, Pinecone, Cohere, Airtable, Notion, and the Header Auth credential "Spreekorb webhook secret" (header `X-Spreekorb-Secret`).
5. **Import** both workflow files, select the credentials, set the Error workflow of the Workbench to Spreekorb Error Handler, publish.
6. **Load the how-to PDFs once:** open the form Upload How-to PDFs, upload `knowledgebase/05` to `08`; expect 26 records in Pinecone.

## Install and run the app

| Variable | What |
|---|---|
| `N8N_WEBHOOK_BASE_URL` | Production webhook base of n8n, `https://<n8n host>/webhook` (not `/webhook-test`) |
| `N8N_WEBHOOK_SECRET` | Value of the n8n credential "Spreekorb webhook secret" |
| `REVIEW_PASSWORD` | Shared password for the Business review tab; not set = the tab stays locked |

Names are in `.env.example`; values only in `.env` (git-ignored) or the Render dashboard.

### Local
1. Python 3.12. `pip install -r requirements.txt` (or only the app: `pip install "gradio>=6,<7" requests python-dotenv`).
2. Copy `.env.example` to `.env` and fill in the three variables.
3. In n8n the workflow Spreekorb Email Workbench is published (production webhooks).
4. From the project folder: `python app/app.py`, open http://localhost:7860.
5. If every call shows "Something went wrong": the terminal prints the reason (`HTTP 403` = secret mismatch, `HTTP 404` = workflow not published or wrong URL, `Config missing` = `.env` not loaded; restart in a new terminal after changing `.env`).

### Render (live)
| Setting | Value |
|---|---|
| Service | Web Service, Free plan, branch `main`, root directory empty |
| Runtime | Python 3.12.8, pinned with `PYTHON_VERSION=3.12.8` (Render's default for new services is 3.14.10) |
| Build command | `pip install "gradio>=6,<7" requests python-dotenv` (app-only; `requirements.txt` also holds the notebook packages) |
| Start command | `python app/app.py` |
| Environment variables | `N8N_WEBHOOK_BASE_URL`, `N8N_WEBHOOK_SECRET`, `REVIEW_PASSWORD`, `PYTHON_VERSION` (Render dashboard only) |
| Port | Render sets `PORT`; the app listens on `0.0.0.0:$PORT` |

Deployed 30 Nov 2026; smoke test on Render passed for all three tabs (rows in Airtable, page in Notion).

## How to use (demo path)
1. **Email queue:** pick a department > Bring new email > the big loader shows the progress > read the email, the draft with its flags, then the guide. Screenshots: [start screen](screenshots/01_header_queue.png), [big loader](screenshots/02_loader_big.png), [workbench](screenshots/03_workbench.png).
2. **Edit:** type an instruction such as "warmer tone" > the draft updates (facts, language and sign-off stay) > Save. Screenshots: [Edit with AI](screenshots/05_edit_with_ai.png), [rewrite loader](screenshots/05_edit_with_ai_rewrite_loader.png), [rewrite result](screenshots/05_edit_with_ai_rewrite_result.png).
3. **Approve** or **Reject** (reject reason without names). The next email loads. Screenshot: [small loader](screenshots/04_loader_small.png).
4. **Write or paste:** paste one of the synthetic emails, same flow. Screenshot: [Write or paste tab](screenshots/06_paste_tab.png).
5. **Business review:** password > scope (one department or All) > Create report > one-pager in the app plus the Notion link. Screenshots: [locked](screenshots/07_review_locked.png), [unlocked](screenshots/07_review_unlocked.png), [review loader](screenshots/08_review_loading.png), [one-pager](screenshots/08_review_report.png), [Notion database](screenshots/09_notion.png).

## Test results
All on synthetic emails; details and limits in `evidence/`.

| Test | What | Result | Source |
|---|---|---|---|
| Smoke test (30 Nov) | 4 emails through the full main line | Queue, procedure and escalation right in 4 of 4; priority exact 3 of 4; 8.8 to 13.9 s per email | `evidence/workbench_smoke_test.csv` |
| Stress test (30 Nov) | 8 hard emails (angry, two requests, mixed language, attachment, off-topic, safety, legal, very short) | Procedure 7 of 8, queue 6 of 8; the v5 draft missed both critical escalations, the guide caught both; threshold raised 0.25 to 0.55 | `evidence/stress_test.md` |
| Timing test (1 Dec) | 10 held-out emails, 3 volunteer testers, each email by hand and with the app | 8.8 vs 3.8 min per email (mean): **5.0 min saved, 57% less time** (measured, self-timed); app faster on 10 of 10 emails; system-measured in-app time median 36.5 s | `evidence/timing_test.md` |
| Threshold re-check (1 Dec) | 16 app runs of the held-out emails | All above 0.55, lowest 0.689, no false "No matching procedure" | `evidence/stress_test.md` |
| Render smoke test (30 Nov) | All three tabs on the live URL | Pass | this file |
| Error tests (1 Dec) | 9 failures on the live n8n workflow: one credential broken at a time, one /save with a non-existent record_id | 9 of 9 logged in Airtable Errors with a reference code; draft kept in 7 of 7 failures after Save Draft; Cohere HTTP 429 3 times (cause to confirm) | `evidence/error_test.md` |

Known limits found by the tests: priority one level off on some emails, Product Support emails sometimes routed to Returns (`evidence/product_support_analysis.md`), occasional promises the policy does not allow (S40) and generic product advice (S52). All go to the prompt v6 sprint; prompt v5 stays frozen.

## Error handling
| Where | What happens |
|---|---|
| App | Every webhook call waits at most 90 s. Timeout, no connection, a non-200 answer or no JSON: the agent sees "Something went wrong, please try again."; the terminal logs only the error type or HTTP code (never the URL or the secret). Buttons unlock again. |
| App | Empty queue and empty emails show a short info message instead of the workbench. |
| App | Business review: wrong password shows an error; the password is checked again on the server before n8n is called; no password set = locked. |
| n8n inputs | Header auth on every webhook; department allowlist; subject max 300 and body max 6,000 characters; record_id cleaned; decision only approve or reject. |
| n8n main line | Empty email: status Skipped, no AI call. A saved draft or guide is reused, never re-run (no double cost). An email that failed midway is released after 30 minutes. |
| n8n AI output | Structured output parsers; code checks on every draft and rewrite (length, sign-off, banned phrases, placeholders, em dash) shown as flags; guide links only from the retrieved procedure (allowlist); below the 0.55 threshold the guide says "No matching procedure. Ask your team lead before you act." |
| n8n LLM format errors | Retry On Fail on Triage + Draft, Rewrite Draft, Write Guide, Write Insights (values from the export `n8n/round2/spreekorb_email_workbench.json`: max tries 2, wait 2000 ms between tries). An answer that does not fit the structured output parser (LLM format error), or any other error in these nodes, is tried again. After the last failed try the Error Handler logs SPK-ERR-<execution id> to Airtable Errors and the app shows "Something went wrong, please try again." |
| n8n failures | Error workflow Spreekorb Error Handler logs execution, node, short error message (max 300 characters) and a reference code SPK-ERR-<execution id> to Airtable Errors (admin only). Tested 1 Dec 2026: 9 failures logged during deliberate failure tests (9 of 9 with a reference code; draft kept in 7 of 7 failures after Save Draft; Cohere HTTP 429 3 times, cause to confirm), see `evidence/error_test.md`. |

## Limits
- Synthetic emails only; real emails can be longer and messier. Attachments are not read.
- One how-to procedure per email (an email with two requests gets a guide for one).
- Prompt v5 limits: priority sometimes off by one level, Product Support vs Returns routing, missed escalation on mixed safety or legal emails (the guide is the safety net). Fixes in the prompt v6 sprint (GTM).
- Business review: the minimum group of 5 is not yet enforced in the flow (D6); fine for synthetic data only.
- Login: Business review has a shared password; Email queue and Write or paste are open to anyone with the URL. Login for all tabs (SSO) is in the GTM plan (D9).
- Free Render plan sleeps; production needs a paid always-on instance in an EU region.
- Cohere answered HTTP 429 "too many requests" 3 times during the error tests (cause to confirm, likely the trial key limit): a production Cohere key and retry with backoff on the Cohere node before real use (`evidence/error_test.md`; risk R11 in `strategy/roi_risk_assessment.md`).
- Before real data: data processing agreements, EU regions, DPIA, works council agreement, deletion job and Art. 50(2) marking (`compliance/gdpr_documentation.md`, `compliance/eu_ai_act_compliance.md`).
- The two n8n test forms have no header auth: deactivate them before real use.

## Screenshots
Live app on Render with synthetic emails only; the last image is the Notion database the Business review writes to.

### Email queue

![Start screen](screenshots/01_header_queue.png)
Start screen: header with the label "AI draft, a person decides. Nothing is sent automatically.", department picker, Bring new email and a 4-step how-to box.

![Big loader](screenshots/02_loader_big.png)
Big loader: 4 phases, 7 steps, last step pulses until n8n answers. Usually 10 to 15 seconds.

![Workbench](screenshots/03_workbench.png)
Workbench: customer email, queue, priority and language chips, the editable AI draft, the how-to guide with steps, tool links and match score, guide feedback, and the Edit with AI, Approve and Reject buttons.

![Small loader](screenshots/04_loader_small.png)
Small loader: while the next email loads, the workbench dims and a bar at the bottom shows the steps.

![Edit with AI](screenshots/05_edit_with_ai.png)
Edit with AI: the agent types how the draft should change, then clicks Rewrite.

![Rewrite loader](screenshots/05_edit_with_ai_rewrite_loader.png)
Rewrite loader: the workbench dims and the bottom bar shows "Rewriting your draft".

![Rewrite result](screenshots/05_edit_with_ai_rewrite_result.png)
Rewrite result: warmer wording and a cleaner sign-off, same facts, guide unchanged; the app says "Draft rewritten. Check it, then Approve or Reject."

### Write or paste

![Write or paste tab](screenshots/06_paste_tab.png)
Write or paste tab: department, subject and text of a synthetic email, Get draft; the how-to box says it is saved to the review queue like a queue email.

### Business review

![Business review locked](screenshots/07_review_locked.png)
Business review locked: for business leads only, password and Unlock.

![Business review unlocked](screenshots/07_review_unlocked.png)
Business review unlocked: scope (All or one department), Create report and a 4-step how-to box.

![Review loader](screenshots/08_review_loading.png)
Review loader: 3 phases (Data, Insights, Publish) with their steps. Usually about 15 seconds.

![Department one-pager (synthetic data)](screenshots/08_review_report.png)
Department one-pager (synthetic data): KPI table, charts for status, contact reasons and priority, escalations, what agents changed, AI recommendations and Open in Notion.

![Notion database Spreekorb department reviews](screenshots/09_notion.png)
Notion database Spreekorb department reviews: one row per review, department level, no agent data.
