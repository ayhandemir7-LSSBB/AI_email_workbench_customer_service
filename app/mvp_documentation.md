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
| Setting | Value |
|---|---|
| Source | this GitHub repository, branch `main` |
| Runtime | Python 3 |
| Build command | `pip install -r requirements.txt` |
| Start command | `python app/app.py` |
| Environment variables | `N8N_WEBHOOK_BASE_URL`, `N8N_WEBHOOK_SECRET` (Render dashboard, never in git) |
| Port | Render sets `PORT`; the app listens on `0.0.0.0:$PORT` (default 7860 locally) |

Notes:
- On the free plan the service sleeps when idle; the first request after a pause is slow.
- The app has no login yet: anyone with the Render URL can open all three tabs, including Business review.
- Every call waits at most 90 s; on an error or timeout the app shows "Something went wrong, please try again".
