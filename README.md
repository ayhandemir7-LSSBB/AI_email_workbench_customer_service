# Spreekorb: AI for email customer service (Ironhack capstone, Round 1)

## Start here

Live demo: https://spreekorb-cs-workbench.onrender.com/ (synthetic data only)

Read in this order:

1. Dashboard: [Tableau Public](https://public.tableau.com/app/profile/ayhan.demir/viz/SpreekorbemailCSAIdraftshuman-approved/Dashboard1#2) and [dashboard_documentation.md](dashboard/dashboard_documentation.md): the problem, the AI use case and the trust evidence on one page.
2. n8n POC: [workflow_documentation.md](n8n/workflow_documentation.md): how an email becomes an AI draft that a person approves.
3. LangSmith: [monitoring_note.md](langsmith/monitoring_note.md): held-out test results, time and cost per draft, and the limits.
4. Cost and timeline: [cost_estimation/](cost_estimation/): business case, payback and when AI would not pay off.
5. Decision: [round1_decision.md](feedback/round1_decision.md): what we keep and what changes for Round 2.

Independent case study. Spreekorb is an invented Berlin e-commerce company (about 500 employees, no AI yet). All data is public or synthetic and is labelled as such.

## Overview

- Client: Spreekorb. CEO Chleo fears that AI is a black box. This project answers with transparency: every number has a source or a label (estimate, measured, synthetic), every AI draft shows a short reason and the policy sections it used, and a person approves every draft. Nothing is sent automatically.
- Focus: email customer service, SLA (first response time) and CSAT (customer satisfaction).
- UC1: email triage plus reply drafts, a human approves (built as the Round 1 POC in n8n).
- UC2: root cause report to the business (described in research/use_cases.md).
- UC3: team-level view, a coaching signal and not a scorecard (team tile M5 in the dashboard).
- Round 1 deliverables: research pack, data prep, Tableau dashboard, n8n POC, LangSmith monitoring sample, cost and timeline, this README.

## Data and privacy

- Data is synthetic or public: Shopzilla (Kaggle) and Tobi-Bueck (Hugging Face, synthetic) are proxy datasets, the Spreekorb emails and the policy documents are invented. Sources are listed in `data/README.md` and `dashboard/dashboard_documentation.md`.
- Team level only, minimum group of 5. No agent names or IDs are recorded.
- Before real use: data processing agreement (DPA), works council (Betriebsrat) agreement and a data protection impact assessment (DPIA), see `n8n/workflow_documentation.md`.
- No keys in the repo. Keys live in a local `.env` file that is git-ignored; `.env.example` lists the names only.

## What is where

| Path | Content |
|---|---|
| `research/` | Sector research (`research/sector_research.md`), opportunities and risks (`research/opportunities_risks.md`), use cases (`research/use_cases.md`) |
| `data/` | Data README (`data/README.md`), processed data in `data/processed/`, timing log (`data/timing_log.csv`); raw downloads are not committed |
| `dashboard/` | Tableau workbook: [Spreekorb email CS_ AI drafts, human-approved.twbx](dashboard/Spreekorb%20email%20CS_%20AI%20drafts%2C%20human-approved.twbx), documentation with the Tableau Public link (`dashboard/dashboard_documentation.md`), metric CSVs in `dashboard/data/` |
| `n8n/` | POC workflow (`n8n/workflow.json`, credentials removed), documentation (`n8n/workflow_documentation.md`), Airtable setup (`n8n/airtable_setup.md`), seed emails (`n8n/airtable_seed.csv`), prompt (`n8n/triage_prompt.md`), screenshots in `n8n/screenshots/` |
| `langsmith/` | Monitoring sample: note (`langsmith/monitoring_note.md`), trace summary (`langsmith/trace_summary.csv`), human review (`langsmith/human_review.csv`), screenshots in `langsmith/screenshots/` |
| `cost_estimation/` | Cost analysis (`cost_estimation/cost_analysis.md`) and timeline (`cost_estimation/timeline_estimate.md`) |
| `knowledgebase/` | Invented Spreekorb policy documents (PDF) used by the draft prompt |
| `decisions/` | Decision log (`decisions/decision_log.md`) |
| `compliance/` | EU AI Act: [eu_ai_act_compliance.md](compliance/eu_ai_act_compliance.md); GDPR: [gdpr_documentation.md](compliance/gdpr_documentation.md); DPIA draft (`compliance/dpia_draft.md`) |
| `strategy/` | Strategic plan + GTM: [strategic_plan.md](strategy/strategic_plan.md) |
| feedback | Round 1 decision (added by card R1-08) |
| `notebooks/` | One task notebook per card (build evidence, run top to bottom) |
| `specs/`, `board.md`, `logs/` | How the project was built: specs, board, agent log |

## How to view the dashboard

1. Open the Tableau Public link: https://public.tableau.com/app/profile/ayhan.demir/viz/SpreekorbemailCSAIdraftshuman-approved/Dashboard1#2

Workbook:
2. Or open the packaged workbook [Spreekorb email CS_ AI drafts, human-approved.twbx](dashboard/Spreekorb%20email%20CS_%20AI%20drafts%2C%20human-approved.twbx) in Tableau Desktop or Tableau Public.
3. Each tile has a headline, a source footer and a SYNTHETIC badge where the numbers are made up. The metric definitions are in `dashboard/dashboard_documentation.md`.
4. No Tableau? See the screenshot: ![Dashboard](dashboard/screenshots/Spreekorb%20email%20CS.png)

## How to run the POC

Needs: Python 3.12, an OpenAI key, a LangSmith key, an n8n account and an Airtable account.

1. Install and set keys: `pip install -r requirements.txt`, copy `.env.example` to `.env` and fill in the values. Variable names: LANGSMITH_API_KEY, LANGSMITH_PROJECT, LANGSMITH_TRACING, OPENAI_API_KEY. Never commit `.env`.
2. Airtable: create the base and the Review queue table as described in `n8n/airtable_setup.md`.
3. n8n: import `n8n/workflow.json` (Workflows > Import from file), paste the Airtable base id and table id, select your Airtable and OpenAI credentials, activate the workflow.
4. Import `n8n/airtable_seed.csv` into the table. Each row gets an AI draft and the status Pending review. A person then sets Approved, Edited or Rejected. Nothing is sent. Details: `n8n/workflow_documentation.md`.
5. LangSmith: run `notebooks/R1-05_langsmith.ipynb` top to bottom (uses OPENAI_API_KEY and LANGSMITH_API_KEY). It writes `langsmith/trace_summary.csv` and `langsmith/monitoring_note.md`.
6. Optional: re-run the other notebooks in `notebooks/` in card order (R1-02a downloads the raw data first).

## About the numbers

The Round 1 part of this README quotes no figures; the Round 2 section below quotes a few headline results, each with its label and source file. Every figure (CSAT, SLA, timing, cost, payback) lives in its source file with its label (estimate, measured or synthetic): `dashboard/dashboard_documentation.md`, `langsmith/monitoring_note.md`, `cost_estimation/cost_analysis.md`.

## Round 2 (MVP and consulting package)

Round 2 builds UC1 as a working MVP and adds the consulting package around it, on synthetic emails only. Live app: https://spreekorb-cs-workbench.onrender.com/ (free plan: the first request wakes it).
Demo video (2:40, AI voice-over, captions): [app/demo/spreekorb_mvp_demo_voiced.mp4](app/demo/spreekorb_mvp_demo_voiced.mp4)
- **UC1 Email Workbench (built):** one email at a time from the queue or pasted; AI draft plus a how-to guide from the department PDF; the agent approves, edits by prompt or rejects. Nothing is sent automatically.
- **UC2 Department review (built):** business leads create a department one-pager, saved to Notion. No agent names.
- **UC3 Team-level view:** pitched only, not built.
- **Stack:** Gradio 6 app on Render, n8n webhooks, OpenAI gpt-4o-mini, Pinecone + Cohere rerank (how-to PDFs only), Airtable, Notion.

**Key results** (each figure with its label and source file):
- Timing test: 5.0 min saved per email, 57% less time (measured, self-timed, lay testers; `evidence/timing_test.md`).
- Error test: 9 failures logged during deliberate failure tests, 9 of 9 with a reference code (measured; `evidence/error_test.md`).
- ROI, expected case: 24.1% at 12 months, 212.9% at 36 months, break-even month 10 (computed from the measured time saved and estimate or synthetic inputs; `strategy/roi_risk_assessment.md`).

**Where to find:**
- Use case and POC: [strategy/use_case_definition.md](strategy/use_case_definition.md), [poc/poc_documentation.md](poc/poc_documentation.md), POC workflow [n8n/workflow.json](n8n/workflow.json)
- ROI, risk and plan: [strategy/roi_risk_assessment.md](strategy/roi_risk_assessment.md), strategic plan [strategy/strategic_plan.md](strategy/strategic_plan.md)
- Compliance (EU AI Act, GDPR, DPIA draft): [compliance/](compliance/)
- MVP: code in [app/](app/), documentation [app/mvp_documentation.md](app/mvp_documentation.md), tests in [evidence/](evidence/)
- Presentation: [presentation/](presentation/) (added 3 Dec)
