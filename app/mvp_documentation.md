# MVP documentation: Spreekorb Email Workbench (stub)

Stub from R2-06. R2-09 writes the full MVP documentation.

## Run and deploy

Card R2-06 (written by `notebooks/R2-06_gradio_app.ipynb`). R2-09 completes this document.

The app (`app/app.py`, Gradio 6) has no business logic: every button calls an n8n webhook of the workflow
**Spreekorb Email Workbench** and shows the answer. It needs two settings, never written in the code:

| Variable | What | Example |
|---|---|---|
| `N8N_WEBHOOK_BASE_URL` | Production webhook base of the n8n instance (no `/webhook-test`) | `https://<n8n host>/webhook` |
| `N8N_WEBHOOK_SECRET` | Value of the n8n Header Auth credential "Spreekorb webhook secret" | (secret, never in git) |

The app sends the secret in the header `X-Spreekorb-Secret`. The header name in the n8n credential must be the same.

### Local run
1. `pip install -r requirements.txt` (Python 3.11 or 3.12).
2. Copy `.env.example` to `.env` and fill in the two variables above (`.env` is in `.gitignore`).
3. In n8n: the workflow Spreekorb Email Workbench is active (production webhooks).
4. From the project folder: `python app/app.py`, then open http://localhost:7860.

### Render (Web Service)

Live: https://spreekorb-cs-workbench.onrender.com/ (synthetic data only). Deployed 30 Nov 2026.

| Setting | Value |
|---|---|
| Service | Web Service, Free plan |
| Source | this GitHub repository, branch `main` |
| Root directory | empty (repository root) |
| Runtime | Python 3.12.8, pinned with the environment variable `PYTHON_VERSION=3.12.8` (Render's default for new services is 3.14.10; pinned to match the local stack) |
| Build command | `pip install "gradio>=6,<7" requests python-dotenv` |
| Start command | `python app/app.py` |
| Environment variables | `N8N_WEBHOOK_BASE_URL`, `N8N_WEBHOOK_SECRET`, `REVIEW_PASSWORD`, `PYTHON_VERSION` (set in the Render dashboard only; no values in git) |
| Port | Render sets `PORT`; the app listens on `0.0.0.0:$PORT` (default 7860 locally) |

Why the build does not use `requirements.txt`: that file also holds the notebook packages. The build installs only the three packages the app needs (app-only build).

Smoke test on Render, 30 Nov 2026 (Ayhan): PASS. Email queue, Write or paste and Business review each worked end to end (rows written in Airtable, page created in Notion).

Notes:
- Free plan: the service sleeps when idle, so the first request after a pause is slow. Open the URL about 2 minutes before a demo.
- The app has no login yet: anyone with the URL can open Email queue and Write or paste; Business review needs a password (next line). The URL is public (README.md); this is an accepted risk until the login for all tabs (part of the GTM plan, R2-13; decisions D7, D9). Synthetic data only: never enter real customer emails or personal data.
- Business review password: one shared password for business leads (`REVIEW_PASSWORD`, checked again on the server before the report is created; not set = the tab stays locked). Demo level only: SSO before real use.
- Before real data: login for all tabs (GTM plan, R2-13), a data processing agreement (DPA) with every service in the chain (Render, n8n, OpenAI, Airtable, Notion, Pinecone, Cohere), a data protection impact assessment (DPIA), a works council (Betriebsrat) agreement, the minimum group of 5 in the n8n flow (D6) and an EU hosting region on Render (EU region, per Ayhan, 1 Dec 2026). See also README.md, section Data and privacy.
- Every call waits at most 90 s; on an error or timeout the app shows "Something went wrong, please try again".
