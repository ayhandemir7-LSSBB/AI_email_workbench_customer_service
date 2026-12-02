# Spreekorb: AI email workbench for customer service (Ironhack AI Consulting capstone)

Spreekorb is an invented Berlin e-commerce company with about 500 employees and no AI yet. All data in this repo is synthetic or public proxy data. The AI writes a draft reply and a step-by-step how-to guide for every customer email. A person then approves, edits or rejects it. Nothing is sent automatically. Business leads get a department review in Notion, at team level and without agent names.

## Start here in 3 steps

1. **Watch the videos.** Marketing video (30 s): [presentation/spreekorb_marketing_video.mp4](presentation/spreekorb_marketing_video.mp4). Voiced demo video (2:40, captions in [app/demo/spreekorb_mvp_demo_voiced.srt](app/demo/spreekorb_mvp_demo_voiced.srt)): [app/demo/spreekorb_mvp_demo_voiced.mp4](app/demo/spreekorb_mvp_demo_voiced.mp4).
2. **Open the presentation:** [presentation.pdf](presentation.pdf) (editable version: [presentation.pptx](presentation.pptx)).
3. **Try the live app:** https://spreekorb-cs-workbench.onrender.com/
   - Free plan: the first request wakes the service, so the first load can take a while.
   - Synthetic data only. Never enter real customer emails.
   - The Business review tab is password-protected for business leads. Access on request.

## Deliverables

| # | Deliverable | Where to find it | What it contains |
|---|---|---|---|
| 1 | Use case definition | [strategy/use_case_definition.md](strategy/use_case_definition.md) | Business problem, company profile, proposed AI solution, stakeholders, success criteria and scope limits. |
| 2 | No-code POC | [poc/poc_documentation.md](poc/poc_documentation.md), [n8n/workflow.json](n8n/workflow.json), [n8n/workflow_documentation.md](n8n/workflow_documentation.md), [n8n/screenshots/](n8n/screenshots/) | Round 1 n8n workflow: AI sorts and drafts each email, a person reviews it in Airtable. |
| 3 | ROI and risk assessment | [strategy/roi_risk_assessment.md](strategy/roi_risk_assessment.md) | Costs, value, ROI in three scenarios, break-even and the risk register. |
| 4 | EU AI Act compliance | [compliance/eu_ai_act_compliance.md](compliance/eu_ai_act_compliance.md) | Risk classification with step-by-step reasoning, mandatory requirements, conformity assessment and technical documentation outline. |
| 5 | GDPR documentation (incl. DPIA draft) | [compliance/gdpr_documentation.md](compliance/gdpr_documentation.md), [compliance/dpia_draft.md](compliance/dpia_draft.md) | Data flow map, processing register, data subject rights, transfers and the DPIA draft. |
| 6 | Strategic deployment and commercialisation plan | [strategy/strategic_plan.md](strategy/strategic_plan.md) | Phases, timeline, go-to-market, stakeholder plan, KPIs per phase and commercial model. |
| 7 | Final presentation | [presentation.pdf](presentation.pdf), [presentation.pptx](presentation.pptx), [presentation/](presentation/) | The slide deck, plus the marketing video and poster. |
| 8 | Working MVP | [app/](app/), [app/mvp_documentation.md](app/mvp_documentation.md), [requirements.txt](requirements.txt), [.env.example](.env.example), [app/demo/spreekorb_mvp_demo_voiced.mp4](app/demo/spreekorb_mvp_demo_voiced.mp4), [n8n/round2/](n8n/round2/), [evidence/](evidence/) | Gradio app, n8n workflows, setup and run steps, demo video and test results. |
| + | Round 1 materials | [research/](research/), [dashboard/](dashboard/), [feedback/](feedback/), [cost_estimation/](cost_estimation/), [langsmith/](langsmith/) | Sector research, Tableau dashboard, Round 1 feedback and decision, cost and timeline, LangSmith monitoring. |

## Key results

Each figure is quoted from its source file, with its label.

- **Time saved (measured, self-timed):** "manual 8.8 min vs app 3.8 min per email (mean, n = 15 runs per mode): 5.0 min saved per email, 57% less time." Source: [evidence/timing_test.md](evidence/timing_test.md). Lay testers on synthetic emails.
- **Error handling (measured):** "9 failures logged during deliberate failure tests (9 of 9 with a reference code; draft kept in 7 of 7 failures after Save Draft". Source: [app/mvp_documentation.md](app/mvp_documentation.md), details in [evidence/error_test.md](evidence/error_test.md).
- **Safety net (measured, n = 8 hard emails):** "the v5 draft missed both critical escalations, the guide caught both". Source: [app/mvp_documentation.md](app/mvp_documentation.md), details in [evidence/stress_test.md](evidence/stress_test.md).
- **ROI, expected case (computed):** "Expected | 5.0 | 80% | 24.1% | 212.9% | month 10" (minutes saved, adoption, ROI 12 months, ROI 36 months, break-even). Computed from the measured time saved and estimate or synthetic inputs. Source: [strategy/roi_risk_assessment.md](strategy/roi_risk_assessment.md).
- **The problem (computed, proxy data):** "73.5% of email CSAT scores are 4-5, against Inbound 82.7% and Outcall 83.2%". Source: [strategy/use_case_definition.md](strategy/use_case_definition.md).

## How it works

1. **Email in.** An agent takes the next email of a department from the queue, or pastes one.
2. **AI sorts.** The AI suggests a queue, a priority and a short reason.
3. **AI drafts + policy check.** The AI writes a reply draft. Code checks (length, sign-off, banned phrases, placeholders) show up as flags.
4. **Guide found.** A step-by-step how-to guide is found in the department PDF. Below the match threshold the guide says "No matching procedure. Ask your team lead before you act."
5. **Person decides.** The agent approves, edits by prompt (tone and wording only) or rejects. Every decision is logged in Airtable without agent names.

Department review: business leads create a one-pager per department, saved to Notion.

Stack: Gradio 6 app on Render, n8n webhooks, OpenAI gpt-4o-mini, Pinecone + Cohere rerank (how-to PDFs only), Airtable, Notion.

## How to run it

Full steps: [app/mvp_documentation.md](app/mvp_documentation.md) and [n8n/round2/workbench_setup.md](n8n/round2/workbench_setup.md).

1. Set up Pinecone, Airtable, Notion and the n8n credentials, then import both workflows from [n8n/round2/](n8n/round2/) and publish them. Keys live only in n8n.
2. Load the how-to PDFs once with the form Upload How-to PDFs (`knowledgebase/05` to `08`).
3. Use Python 3.12 and run `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and fill in `N8N_WEBHOOK_BASE_URL`, `N8N_WEBHOOK_SECRET` and `REVIEW_PASSWORD`. Never commit `.env`.
5. From the project folder run `python app/app.py` and open http://localhost:7860.

## Data, privacy and compliance

- **Synthetic data only.** The emails and policy documents are invented. Shopzilla (Kaggle) and Tobi-Bueck (Hugging Face, synthetic) are proxy datasets. Sources: [data/README.md](data/README.md).
- **Team level only.** Minimum group of 5. No agent names or IDs are recorded.
- **No keys in the repo.** Keys live in a git-ignored `.env` file or in n8n and Render. [.env.example](.env.example) lists the names only.
- **Before real data:** data processing agreements, a works council agreement and DPIA sign-off with the DPO. Details: [compliance/](compliance/).

## Repository map

| Folder | What is in it |
|---|---|
| [app/](app/) | Gradio app, MVP documentation, screenshots and the demo video |
| [n8n/](n8n/) | Round 1 POC workflow; [n8n/round2/](n8n/round2/) holds the MVP workflows and setup |
| [knowledgebase/](knowledgebase/) | Invented Spreekorb policy and how-to PDFs used by the AI |
| [evidence/](evidence/) | Timing, stress, error and smoke tests of the MVP |
| [strategy/](strategy/) | Use case definition, ROI and risk, strategic plan |
| [compliance/](compliance/) | EU AI Act, GDPR and DPIA draft |
| [poc/](poc/) | POC documentation |
| [presentation/](presentation/) | Marketing video and poster (deck: [presentation.pdf](presentation.pdf)) |
| [research/](research/) | Round 1 sector research, opportunities and risks, use cases |
| [dashboard/](dashboard/) | Round 1 Tableau dashboard and documentation |
| [data/](data/) | Processed synthetic and proxy data; raw downloads are not committed |
| [langsmith/](langsmith/) | Round 1 LangSmith monitoring sample |
| [cost_estimation/](cost_estimation/) | Round 1 cost and timeline (superseded by the ROI file) |
| [feedback/](feedback/) | Round 1 feedback and decision |
| [brand/](brand/) | Spreekorb logo and icons |
| [decisions/](decisions/), [specs/](specs/), [logs/](logs/), [board.md](board.md) | How the project was built: decision log, card specs, agent log, board |

## Limits

- Synthetic emails only. Real emails can be longer and messier, and attachments are not read ([app/mvp_documentation.md](app/mvp_documentation.md)).
- Prompt v5 limits: priority is sometimes off by one level, Product Support emails are sometimes routed to Returns, and the draft missed escalation on mixed safety or legal emails. The guide is the safety net. Fixes are planned for the prompt v6 sprint ([evidence/stress_test.md](evidence/stress_test.md), [evidence/product_support_analysis.md](evidence/product_support_analysis.md)).
- No claim of compliance. The EU AI Act, GDPR and DPIA files are our assessment, not legal advice, and must be confirmed by Spreekorb's legal counsel and DPO before real use ([compliance/](compliance/)).
