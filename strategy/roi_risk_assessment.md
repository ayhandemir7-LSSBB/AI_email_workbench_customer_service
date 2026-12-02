# ROI and risk assessment: Email Workbench (R2-10)

Written on 1 Dec 2026 (card R2-10). Every number is computed from the one set of model assumptions below or from the evidence files, and carries a label: measured, computed, estimate or synthetic. Spreekorb is an invented company; the volume is a Shopzilla proxy (real data from another company). Prices are list prices found on 1 Dec 2026: check before buying.

This file supersedes the value case in cost_estimation/cost_analysis.md (Round 1, kept frozen): the measured saving from the R2-07 timing test (5.0 min per email, evidence/timing_test.md) replaces the Round 1 estimate (10 min). Round 1 costs that still apply (day rate, build days, salary, volume) are reused from that file.

**Summary (computed from the tables below):**

| Scenario | Minutes saved per email | Adoption | ROI 12 months | ROI 36 months | Break-even |
| --- | --- | --- | --- | --- | --- |
| Conservative | 2.3 | 56% | -67.1% | -3.0% | not within 36 months (month 38, extrapolated) |
| Expected | 5.0 | 80% | 24.1% | 212.9% | month 10 |
| High | 8.1 | 90% | 157.6% | 489.0% | month 6 |
| Before the corrections (expected, first version) | 5.0 | 56% | -23.6% | 92.2% | month 16 |

**Two modelling corrections (follow-up, 1 Dec 2026):** (1) an hour saved is now valued at the cost per productive hour (22.89 EUR/h: paid hours minus holiday, public holidays and sick days) instead of the cost per paid hour (19.88 EUR/h); training uses the same rate. (2) Adoption is now the share of emails handled in the workbench after rollout and training (80% expected, estimate), not the willingness before training (56% in the synthetic pulse), which becomes the conservative floor. Prices, costs, minutes saved, ramp-ups and the ROI formula are unchanged.

ROI = (Net Benefit / Total Cost) x 100. Net Benefit = cumulative value minus cumulative total cost; Total Cost = upfront + ongoing costs over the period. Successor models (GPT-5.4 mini with EU processing, cohere-rerank-4-fast) are costed from the start of the pilot in all three scenarios.

## Upfront costs

Day rate = 95 EUR/h x 8 h = 760 EUR/day (estimate, cost_estimation/cost_analysis.md). All upfront costs are booked in month 1 (simplification).

| Item | Basis | EUR | Label | Source |
| --- | --- | --- | --- | --- |
| Pilot build | 15 days x 760 EUR | 11,400 | estimate | cost_estimation/cost_analysis.md; cost_estimation/timeline_estimate.md |
| Rollout build | 10 days x 760 EUR | 7,600 | estimate | cost_estimation/cost_analysis.md; cost_estimation/timeline_estimate.md |
| Compliance work (DPO / legal) | full DPIA review 16 h + DPAs 7 processors x 2 h + works agreement 16 h = 46 h x 95 EUR | 4,370 | estimate | decision D8; compliance/gdpr_documentation.md; app/mvp_documentation.md; knowledgebase/source/04_works_agreement_ai.md |
| Agent training | 80 agents x (0.25 h walkthrough + 1.0 h practice) x 22.89 EUR/h | 2,289 | estimate | agent count = respondents of the synthetic team pulse (data/processed/synthetic_team_pulse.csv; the real count is not available); walkthrough: knowledgebase/source/09_how_to_review_an_ai_draft.md; agent cost per productive hour (Quantified business value) |
| First model migration (before the pilot) | 3 days x 760 EUR | 2,280 | estimate | own estimate; rerank-v3.5 is deprecated (https://docs.pinecone.io/models/cohere-rerank-3.5.md); covers the move to rerank-4-fast and GPT-5.4 mini: held-out eval (LangSmith), stress set, threshold re-tune, prompt check |
| **Total upfront (in ROI)** | | **27,939** | computed | sum of the rows above |

### Sunk, not in ROI

| Item | Basis | EUR | Label | Source |
| --- | --- | --- | --- | --- |
| Round 1 prototype | 10 days x 760 EUR | 7,600 | estimate | cost_estimation/cost_analysis.md |
| Round 2 MVP | 10 days x 760 EUR | 7,600 | estimate | own estimate, no source |

## Ongoing costs

### AI usage per email (estimate from token counts)

Calls per email counted from n8n/round2/spreekorb_email_workbench.json (read only). Token counts: tiktoken o200k_base, mean over the 16 app runs in evidence/timing_test_airtable_export.csv (synthetic emails). Input = system prompt text from the JSON + the parser schema + a typical email, draft and procedure (the procedure text uses the guide_steps length as a proxy). Output = the JSON fields the structured parser returns. The draft system prompt holds prompt v5 (n8n/triage_prompt.md) plus the policy and guardrail texts.

| Call | n8n node | When | Rate per email | Input tokens | Output tokens | Label |
| --- | --- | --- | --- | --- | --- | --- |
| Triage + draft (LLM) | Triage + Draft | always | 1.00 | 3,210 | 139 | estimate from token counts |
| How-to guide (LLM) | Write Guide | procedure found (score at least 0.55) | 1.00 (measured, Airtable export) | 809 | 168 | estimate from token counts |
| Rewrite (LLM) | Rewrite Draft | agent edits by prompt | 0.38 (measured, share of rows with edit_count above 0) | 1,647 | 99 | estimate from token counts |
| Embedding | OpenAI Embeddings (search) | always | 1.00 | 105 | 0 | estimate from token counts |
| Rerank | Cohere Rerank (rerank-v3.5 in the MVP, costed: rerank-4-fast; top 8 candidates) | always | 1.00 | 1 search | | computed |
| **Per email (LLM, weighted, from unrounded means)** | | | | **4,636** | **345** | estimate from token counts |

Business review (UC2) is not per email: 22 runs/month (estimate) x Write Insights (1,724 input, 400 output tokens, estimate).

**Cross-check with LangSmith (Round 1, measured, draft call only, langsmith/trace_summary.csv timing_10):** 3,107.2 input and 128.9 output tokens, 0.000380 USD per draft (measured). Our token-count estimate for the same call on gpt-4o-mini: 3,210 input and 139 output tokens, 0.000565 USD (estimate from token counts). Ratio estimate / measured: input tokens 1.03, cost 1.49. List price on LangSmith's own token counts gives 0.000543 USD (computed, ratio 1.04): the token counts agree; the measured cost is lower than list-price math (possibly cached input pricing, not verified), so our estimate at full list price is on the safe side.

### Two model generations side by side (same token counts)

| Item | gpt-4o-mini + rerank-v3.5 (MVP today, comparison only) | GPT-5.4 mini with EU processing + rerank-4-fast (costed) | Label |
| --- | --- | --- | --- |
| LLM price, USD per 1M tokens (input / output) | 0.15 / 0.6 | 0.75 / 4.5 + 10% EU processing | estimate |
| LLM calls per email, USD | 0.000902 | 0.005531 | estimate from token counts |
| Embedding per email, USD | 0.000002 | 0.000002 | estimate from token counts |
| Rerank per email, USD | 0.002000 | 0.002000 | estimate |
| **AI cost per email, USD** | **0.002904** | **0.007534** | estimate from token counts |
| AI cost per email, EUR | 0.00265 | 0.00687 | estimate |
| AI cost per month, EUR (3,017 emails + business review) | 8.00 | 20.80 | estimate |

- gpt-4o-mini is a legacy option (https://www.developersdigest.tech/models/gpt-4o-mini); the scenarios cost GPT-5.4 mini from the pilot start (no rollout on a deprecated model). A newer model can return longer outputs than our token counts; the x 10 sensitivity under ROI covers this.
- cohere-rerank-3.5 is deprecated (https://docs.pinecone.io/models/cohere-rerank-3.5.md). The successor cohere-rerank-4-fast costs about the same per search (https://docs.pinecone.io/models/cohere-rerank-4-fast ; https://safeguard.sh/models/cohere-rerank-v4-0-fast) but returns different scores, so the 0.55 threshold must be re-tuned (in the first migration).
- Embedding price: 0.02 USD per 1M tokens (https://developers.openai.com/api/docs/pricing, text-embedding-3-small; the JSON sets no model, so the n8n default is assumed). It is 0.03% of the AI cost per email: immaterial.

### Tools and running costs per month

USD prices converted at 0.9123 EUR per USD (estimate, cost_estimation/cost_analysis.md).

| Item | Plan | Basis | EUR/month | Label | Source |
| --- | --- | --- | --- | --- | --- |
| n8n Cloud | Pro | 7,187 executions/month | 60.00 | estimate | https://www.cloudzero.com/blog/n8n-pricing/ (Pro, 10,000 executions) |
| Pinecone | Standard (EU region) | 50 USD monthly minimum | 45.62 | estimate | https://www.pinecone.io/pricing/md/ (Standard; EU region for production) |
| Render | Starter web service | 7 USD/month, always on; workspace fee to confirm | 6.39 | estimate | https://community.render.com/t/question-about-pricing-for-two-web-services-on-render/27016 (Starter, always on; workspace plan fee to confirm) |
| Notion | Plus | 4 members x 10 USD | 36.49 | estimate | https://www.lilachbullock.com/notion-pricing/ (Plus, annual; Business 20) |
| Airtable | Team | 3 editors x 20 USD | 54.74 | estimate | cost_estimation/cost_analysis.md (Airtable Team, https://support.airtable.com/docs/airtable-plans) |
| LangSmith | Plus | 2 seats x 39 USD | 71.16 | estimate | cost_estimation/cost_analysis.md (LangSmith Plus, https://www.langchain.com/pricing) |
| AI usage (GPT-5.4 mini EU + rerank-4-fast) | usage | 3,017 emails x 0.00687 EUR + business review | 20.80 | estimate | token counts above |
| Maintenance allowance | | 1 day per quarter x 760 EUR / 3 | 253.33 | estimate | own estimate |
| **Total ongoing per month** | | | **548.53** | computed | sum of the rows above |

- n8n executions per email = queue or paste (1) + rewrite when used (0.38) + save (1) = 2.38 (computed from the workflow and the Airtable export); x 3,017 emails + 22 review runs = 7,187 per month: the Pro plan fits (2,500 on Starter, 10,000 on Pro). Error handler runs are not counted (rare).
- LangSmith is kept: monitoring is in the plan (post-deployment monitoring plan, compliance/eu_ai_act_compliance.md) and the re-evaluation after every model change runs in LangSmith.
- Pinecone: the 26-procedure index fits the free Starter plan, but production with an EU region is costed on Standard.
- Render: Starter keeps the app awake (the Free plan sleeps). The workspace plan fee is to confirm and is not costed.
- Not costed (as in Round 1): Airtable EU data residency (Enterprise Scale only, compliance/gdpr_documentation.md), Tableau Cloud.
- All prices are list prices from the pages cited, most of them third-party summaries (developersdigest, mindstudio, safeguard.sh, cloudzero, lilachbullock, the Render community forum). Check before buying: re-check each price on the vendor page.

### Second model migration

One more LLM change inside the 36 months, in month 19 (estimate): 2 days x 760 EUR = 1,520 EUR (estimate). It is part of the 36-month total cost in every scenario.

## Quantified business value

### Measured time saved (R2-07 timing test)

| Measure | Value | Label | Source |
| --- | --- | --- | --- |
| Manual, mean minutes per email | 8.8 (n = 15 runs) | measured, self-timed | evidence/timing_test.csv |
| App, mean minutes per email | 3.8 (n = 15 runs) | measured, self-timed | evidence/timing_test.csv |
| **Saved, mean (expected case)** | **5.0 min** | measured, self-timed | evidence/timing_test.csv (headline in evidence/timing_test.md) |
| Saved, median manual minus median app | 3.9 min (computed from seconds; the rounded medians 7.3 and 3.5 in evidence/timing_test.md give 3.8) | computed | evidence/timing_test.csv |
| Saved per email (10 emails): 25th percentile (conservative case) | 2.3 min | computed | evidence/timing_test.csv |
| Saved per email: median | 4.3 min | computed | evidence/timing_test.csv |
| Saved per email: 75th percentile (high case) | 8.1 min | computed | evidence/timing_test.csv |
| Saved per email: range | 1.8 to 11.2 min | computed | evidence/timing_test.csv |
| In-app AI time (draft request to decision) | median 36.5 s, mean 41 s, about 18% of the mean app time | measured, system | evidence/timing_test_airtable_export.csv |

- Testers: 3 volunteer neighbours without customer service experience, not agents; self-timed with a stopwatch; synthetic emails; simulated tools (evidence/timing_test.md, Limits).
- Scenario minutes use the per-email spread, not the per-tester range: the tester briefing promises results per mode, language, email or block, never per tester (evidence/timing_test.md).
- The AI part takes about 40 s. Most of the saving comes from the how-to guide (knowing what to do and which tool step comes next), not only from typing less.
- Trained agents may be faster by hand than lay testers, so the saving for agents is not known yet; the pilot re-measures it per email with agents (cost_estimation/timeline_estimate.md, pilot exit criteria).

### Cost of an hour saved (per productive hour)

An hour saved is worth what an agent costs per hour actually worked, not per paid hour: holidays, public holidays and sick days are paid but not worked.

| Step | Value | Label | Source |
| --- | --- | --- | --- |
| Paid hours per year | 52.2 weeks x 40 h = 2,088.0 h | estimate | Assumptions table |
| Minus days not worked | (28 holiday + 10 public holidays + 14.6 sick days) x 8 h = 420.8 h | estimate; sick days measured | holiday: typical German employer (statutory minimum 20 days); public holidays: Berlin calendar; sick days: Destatis 2025 |
| **Productive hours per year** | **1,667.2 h** (138.9 h per month) | computed | from the two rows above |
| Employer cost per year | 2,650 EUR x 1.2 x 12 = 38,160 EUR | estimate | cost_estimation/cost_analysis.md; overhead 1.2 kept (employer social security share about 21% of gross pay in 2026, https://taxfix.de/ratgeber/buchhaltung/lohnnebenkosten/) |
| **Agent cost per productive hour** | **22.89 EUR/h** | computed | employer cost / productive hours |
| Round 1 basis: cost per paid hour (comparison only) | 19.88 EUR/h (2,650 x 1.2 / 160 h) | estimate | cost_estimation/cost_analysis.md |

### Value per month

Value per month = minutes saved / 60 x 3,017 emails (computed, Shopzilla proxy) x adoption share x agent cost per productive hour 22.89 EUR/h (computed).

| Scenario | Minutes saved (label) | Adoption (label) | Hours freed per month | Value EUR/month after ramp-up | Label |
| --- | --- | --- | --- | --- | --- |
| Conservative | 2.3 (computed) | 56% (synthetic) | 66.2 | 1,515 | estimate |
| Expected | 5.0 (measured) | 80% (estimate) | 202.3 | 4,630 | estimate |
| High | 8.1 (computed) | 90% (estimate) | 365.7 | 8,371 | estimate |

### What the freed time buys

- Time saved is **capacity, not headcount**: agents work the backlog, answer more emails within the first-response target (24 h for 90% of emails, target proposed, research/sector_research.md) and spend more time on hard cases (CSAT target 85%, proposed).
- No SLA or CSAT gain is claimed in numbers. Both are tracked at team level (minimum group of 5) in the pilot.
- The value line prices the freed hours at agent cost. It turns into money only if the capacity is used (Risk register, R7).

### What is not counted

- Faster onboarding of new agents: the lay testers had their largest savings on the multi-step cases, where the guide shows what to do next.
- Fewer wrong promises reaching customers: drafts and guide flags let agents catch errors before sending; avoided complaints and refunds are not priced.
- SLA and CSAT effects: faster first responses and better replies are expected but not claimed in numbers until the pilot measures them.
- Reuse of the review data: edits, rejects and guide feedback feed the department review for business leads and the next prompt version.

## ROI (12 and 36 months)

ROI = (Net Benefit / Total Cost) x 100. Net Benefit = cumulative value minus cumulative total cost. Total Cost = upfront + ongoing costs over the period (incl. the second model migration). Monthly model, month 1 = pilot start.

### Scenario inputs

| Scenario | Minutes saved per email | Adoption share | Ramp-up (value factor in the first months) | Label and source |
| --- | --- | --- | --- | --- |
| Conservative | 2.3 | 56% | 3 months 0, then 3 months 50%, then 100% | minutes: computed; adoption: synthetic; ramp: estimate (see Assumptions table) |
| Expected | 5.0 | 80% | 2 months one team of 8 (12.5%, estimate: assumes equal team sizes; the pulse has 10 per team), then 2 months 50%, then 100% | minutes: measured; adoption: estimate; ramp: estimate (see Assumptions table) |
| High | 8.1 | 90% | 1 month one team of 8 (12.5%, estimate: assumes equal team sizes; the pulse has 10 per team), then 1 month 50%, then 100% | minutes: computed; adoption: estimate; ramp: estimate (see Assumptions table) |

Why these adoption shares: the synthetic pulse (56% "would use") measures staff willingness before any training. The model needs something else: the share of emails handled in the workbench after rollout and training, when the workbench is the standard way to open an email and every agent has been trained (works agreement section 6). That share should be well above the willingness before training, so 56% is the conservative floor, 80% the expected case and 90% the high case (estimates). Agents may still ignore any draft (works agreement section 3), so no case assumes 100%. The pilot measures the real share at team level (minimum group of 5).

### Results

| Scenario | Months | Cumulative value EUR | Total cost EUR | Net benefit EUR | ROI |
| --- | --- | --- | --- | --- | --- |
| Conservative | 12 | 11,360 | 34,521 | -23,161 | -67.1% |
| Conservative | 36 | 47,711 | 49,206 | -1,495 | -3.0% |
| Expected | 12 | 42,830 | 34,521 | 8,309 | 24.1% |
| Expected | 36 | 153,957 | 49,206 | 104,751 | 212.9% |
| High | 12 | 88,940 | 34,521 | 54,418 | 157.6% |
| High | 36 | 289,838 | 49,206 | 240,632 | 489.0% |

| Scenario | Payback (break-even month) | Label |
| --- | --- | --- |
| Conservative | not within 36 months (month 38, extrapolated) | computed |
| Expected | month 10 | computed |
| High | month 6 | computed |

All values are computed from the inputs in the Assumptions table; the results carry the weakest label of their inputs (estimate).

### Sensitivity: AI cost per email x 10

AI usage cost per month x 10 (20.80 to 208.04 EUR), for example a price rise or much longer outputs. gpt-4o-mini is shown for comparison only.

| Scenario | ROI 12 base | ROI 12 with AI cost x 10 | ROI 36 base | ROI 36 with AI cost x 10 | Break-even base | Break-even with AI cost x 10 | ROI 36 on gpt-4o-mini (comparison) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Conservative | -67.1% | -69.1% | -3.0% | -14.7% | not within 36 months (month 38, extrapolated) | not within 36 months (month 47, extrapolated) | -2.1% |
| Expected | 24.1% | 16.5% | 212.9% | 175.2% | month 10 | month 11 | 215.8% |
| High | 157.6% | 141.9% | 489.0% | 418.1% | month 6 | month 6 | 494.6% |

Reading (expected case): break-even moves by 1 month and ROI 36 by 37.7 points. Break-even hardly changes. ROI 36 drops, because at x 10 the AI usage costs 208.04 EUR/month, about 28% of the running cost (208.04 / (548.53 + 187.23) = 735.76 EUR/month). The model price matters, so set the OpenAI spending limit.

### Sensitivity: break-even volume

The volume (3,017 emails per month) is a Shopzilla proxy, not Spreekorb data. Emails per month needed to break even in the expected case (same minutes, adoption and ramp-up; AI usage and the n8n plan scale with volume):

| Horizon | Emails per month needed | Share of the proxy volume | Label |
| --- | --- | --- | --- |
| 12 months | 2,429 | 81% | computed |
| 36 months | 929 | 31% | computed |

### Round 1 vs Round 2

| Item | Round 1 case (cost_analysis.md) | Round 2 expected case (this file) |
| --- | --- | --- |
| Minutes saved per email | 10 (estimate: manual 15 min estimate minus 5 min self-reported) | 5.0 (measured, self-timed, R2-07) |
| Adoption share | 100% (implicit) | 80% (estimate: share of emails in the workbench after rollout) |
| Value of an hour saved | 19.88 EUR per paid hour | 22.89 EUR per productive hour |
| Value per month after ramp-up, EUR | 9,994 | 4,630 |
| Running cost per month, EUR | 187 (AI + 3 tools) | 549 (AI on successor models + 6 tools + maintenance) |
| Upfront in payback, EUR | 19,000 (build only) | 27,939 (build, compliance, training, first migration) |
| Payback | 1.9 months (build / net per month, no ramp-up) | month 10 (cumulative, with ramp-up) |

Why it changed: the measured saving (5.0 min) is about half the Round 1 estimate; only part of the emails go through the tool (adoption); the value starts after a pilot ramp-up; and Round 2 adds the costs Round 1 left out (compliance work, training, Pinecone, Cohere, Notion, Render, maintenance, model migrations). The Round 1 manual baseline (15 min) was an estimate; the R2-07 testers took 8.8 min by hand.

## Assumptions table

Every input of the model. Values are model assumptions or are computed from the evidence files.

| Item | Value | Unit | Label | Source |
| --- | --- | --- | --- | --- |
| usd_eur | 0.9123 | EUR per USD | estimate | cost_estimation/cost_analysis.md (tradingview.com USDEUR, 27 Nov 2026) |
| rate_h | 95 | EUR/h | estimate | cost_estimation/cost_analysis.md (freelancermap Freelancer-Kompass 2026, https://www.freelancermap.de/blog/stundensatz-it-freelancer/) |
| hours_day | 8 | h/day | estimate | cost_estimation/cost_analysis.md (own assumption) |
| days_pilot | 15 | days | estimate | cost_estimation/cost_analysis.md and cost_estimation/timeline_estimate.md (own estimate) |
| days_rollout | 10 | days | estimate | cost_estimation/cost_analysis.md and cost_estimation/timeline_estimate.md (own estimate) |
| days_prototype | 10 | days | estimate | cost_estimation/cost_analysis.md (Round 1 prototype, sunk, not in ROI) |
| days_mvp | 10 | days | estimate | own estimate, no source (Round 2 MVP build, sunk, not in ROI) |
| volume | 3017 | emails/month | computed | research/sector_research.md, cost_estimation/cost_analysis.md (Shopzilla busiest month, real-data proxy, not Spreekorb; https://www.kaggle.com/datasets/ddosad/ecommerce-customer-service-satisfaction) |
| salary | 2650 | EUR/month gross | estimate | cost_estimation/cost_analysis.md (BA Entgeltatlas, gehalt.de) |
| overhead | 1.2 | factor | estimate | cost_estimation/cost_analysis.md (own estimate); employer social security share about 21% of gross pay in 2026, https://taxfix.de/ratgeber/buchhaltung/lohnnebenkosten/ |
| hours_month | 160 | h/month | estimate | cost_estimation/cost_analysis.md (paid hours; Round 1 basis, used only for the Round 1 comparison) |
| weeks_year | 52.2 | weeks/year | estimate | calendar average (365 / 7) |
| hours_week | 40 | h/week | estimate | full-time week, own assumption |
| holiday_days | 28 | working days/year | estimate | typical German employer; statutory minimum 20 days in a 5-day week |
| public_holidays | 10 | working days/year | estimate | Berlin public holiday calendar |
| sick_days | 14.6 | working days/year | measured | Destatis, sick days per employee in 2025, https://www.destatis.de/DE/Themen/Arbeit/Arbeitsmarkt/Indikatoren-Qualitaet-Arbeit/Dimension-2/krankenstand.html |
| r1_tools_eur | 185.9 | EUR/month | estimate | cost_estimation/cost_analysis.md section 3 (n8n Pro, LangSmith 2 seats, Airtable 3 seats) |
| r1_ai_eur_draft | 0.000347 | EUR/draft | measured | cost_estimation/cost_analysis.md section 2 (langsmith/trace_summary.csv timing_10) |
| dpia_review_h | 16 | h | estimate | own estimate; full DPIA review before real data (decision D8, compliance/gdpr_documentation.md) |
| dpa_processors | 7 | processors | computed | app/mvp_documentation.md, "Before real data" (Render, n8n, OpenAI, Airtable, Notion, Pinecone, Cohere) |
| dpa_h_each | 2 | h per processor | estimate | own estimate (DPA review, region and transfer check) |
| works_agr_h | 16 | h | estimate | own estimate; works agreement draft 0.3 to signature (knowledgebase/source/04_works_agreement_ai.md) |
| legal_rate_h | 95 | EUR/h | estimate | own assumption: DPO / legal time costed at the consultant rate from cost_estimation/cost_analysis.md |
| walkthrough_h | 0.25 | h per agent | estimate | knowledgebase/source/09_how_to_review_an_ai_draft.md ("about 15 minutes, estimate") |
| practice_h | 1.0 | h per agent | estimate | own estimate (practice on synthetic emails; works agreement section 6: training before use) |
| migr1_days | 3 | days | estimate | own estimate: move to the successor models before the pilot (rerank-4-fast and GPT-5.4 mini): held-out eval in LangSmith, stress set, threshold re-tune, prompt check |
| migr2_days | 2 | days | estimate | own estimate: next LLM change inside 36 months, same re-evaluation |
| migr2_month | 19 | month | estimate | own estimate (mid-period; model release dates are not known) |
| maint_days_q | 1 | days per quarter | estimate | own estimate (small maintenance allowance) |
| p_4omini_in | 0.15 | USD per 1M input tokens | estimate | https://www.developersdigest.tech/models/gpt-4o-mini (citing developers.openai.com) |
| p_4omini_out | 0.6 | USD per 1M output tokens | estimate | https://www.developersdigest.tech/models/gpt-4o-mini (citing developers.openai.com) |
| p_54mini_in | 0.75 | USD per 1M input tokens | estimate | https://www.developersdigest.tech/models/gpt-5-4-mini |
| p_54mini_out | 4.5 | USD per 1M output tokens | estimate | https://www.developersdigest.tech/models/gpt-5-4-mini |
| eu_uplift | 0.1 | share | estimate | https://www.developersdigest.tech/models/gpt-5-4-mini (regional processing +10%); compliance/gdpr_documentation.md (OpenAI EU data residency) |
| p_embed | 0.02 | USD per 1M tokens | estimate | https://developers.openai.com/api/docs/pricing (text-embedding-3-small; model assumed: n8n default, the JSON sets 1536 dimensions and no model) |
| p_rerank | 2.0 | USD per 1,000 searches | estimate | https://www.mindstudio.ai/models/rerank-v3-5 ; successor https://docs.pinecone.io/models/cohere-rerank-4-fast and https://safeguard.sh/models/cohere-rerank-v4-0-fast (about the same) |
| p_pinecone | 50 | USD/month minimum | estimate | https://www.pinecone.io/pricing/md/ (Standard; EU region for production) |
| p_n8n_starter | 24 | EUR/month | estimate | https://www.cloudzero.com/blog/n8n-pricing/ (Starter, 2,500 executions; used to pick the plan) |
| n8n_starter_lim | 2500 | executions/month | estimate | https://www.cloudzero.com/blog/n8n-pricing/ |
| p_n8n_pro | 60 | EUR/month | estimate | https://www.cloudzero.com/blog/n8n-pricing/ (Pro, 10,000 executions) |
| n8n_pro_lim | 10000 | executions/month | estimate | https://www.cloudzero.com/blog/n8n-pricing/ |
| p_render | 7 | USD/month | estimate | https://community.render.com/t/question-about-pricing-for-two-web-services-on-render/27016 (Starter, always on; workspace plan fee to confirm) |
| p_notion | 10 | USD per member/month | estimate | https://www.lilachbullock.com/notion-pricing/ (Plus, annual; Business 20) |
| notion_seats | 4 | members | estimate | own estimate: one business lead per department (4 queues, strategy/use_case_definition.md) |
| p_airtable | 20 | USD per seat/month | estimate | cost_estimation/cost_analysis.md (Airtable Team, https://support.airtable.com/docs/airtable-plans) |
| airtable_seats | 3 | editors | estimate | cost_estimation/cost_analysis.md (own estimate) |
| p_langsmith | 39 | USD per seat/month | estimate | cost_estimation/cost_analysis.md (LangSmith Plus, https://www.langchain.com/pricing) |
| langsmith_seats | 2 | seats | estimate | cost_estimation/cost_analysis.md (own estimate) |
| review_runs | 22 | runs/month | estimate | own estimate: 5 scopes (4 departments + All) about weekly |
| review_in_tok | 1500 | tokens per run (payload) | estimate | own estimate (aggregates + agent notes; system prompt counted from the JSON) |
| review_out_tok | 400 | tokens per run | estimate | own estimate |
| cons_saved | p25 | per-email saving | computed | evidence/timing_test.csv: 25th percentile of the per-email savings (measured, self-timed) |
| exp_saved | mean | saving | measured | evidence/timing_test.csv: mean manual minus mean app (self-timed, R2-07 headline) |
| high_saved | p75 | per-email saving | computed | evidence/timing_test.csv: 75th percentile of the per-email savings (measured, self-timed) |
| cons_adoption | pulse | share of emails | synthetic | data/processed/synthetic_team_pulse.csv: share "would use" BEFORE training (synthetic, not Spreekorb staff); used as the floor |
| exp_adoption | 0.8 | share of emails | estimate | own estimate: share of emails handled in the workbench AFTER rollout and training, when the workbench is the standard way to open an email; the pilot measures it (team level, minimum group of 5) |
| high_adoption | 0.9 | share of emails | estimate | own estimate: as expected, with fewer emails handled outside the workbench (agents may ignore any draft, works agreement section 3) |
| cons_ramp | 3 months 0, then 3 months 50% | value factor | estimate | own estimate: pilot value not counted, slow rollout |
| exp_ramp | 2 months one team, then 2 months 50% | value factor | estimate | works agreement section 7 (pilot 8 weeks, one team); team count from the synthetic pulse; 50% own estimate |
| high_ramp | 1 month one team, then 1 month 50% | value factor | estimate | own estimate: fast rollout |
| saved_mean | 5.03 | min/email | measured | evidence/timing_test.csv (mean manual minus mean app, self-timed) |
| saved_p25 | 2.34 | min/email | computed | evidence/timing_test.csv (per-email savings, 25th percentile) |
| saved_p75 | 8.08 | min/email | computed | evidence/timing_test.csv (per-email savings, 75th percentile) |
| pulse_yes_share | 0.562 | share | synthetic | data/processed/synthetic_team_pulse.csv (willingness before training; conservative adoption) |
| pulse_teams | 8 | teams | synthetic | data/processed/synthetic_team_pulse.csv |
| agents | 80 | agents | estimate | respondent count of data/processed/synthetic_team_pulse.csv (synthetic); real count not available |
| productive_h_year | 1667.2 | h/year | computed | weeks_year x hours_week minus (holiday_days + public_holidays + sick_days) x hours_day |
| productive_h_month | 138.9 | h/month | computed | productive_h_year / 12 |
| agent_cost_h | 22.889 | EUR per productive hour | computed | salary x overhead x 12 / productive_h_year (used for value and training) |
| agent_cost_h_paid | 19.875 | EUR per paid hour | computed | cost_estimation/cost_analysis.md (salary x overhead / hours_month; Round 1 comparison only) |
| break_even_volume_12 | 2429 | emails/month | computed | expected case, this file (Sensitivity: break-even volume) |
| break_even_volume_36 | 929 | emails/month | computed | expected case, this file (Sensitivity: break-even volume) |
| day_rate | 760 | EUR/day | computed | cost_estimation/cost_analysis.md (rate_h x hours_day) |
| guide_rate | 1.000 | share of emails | measured | evidence/timing_test_airtable_export.csv (guide_score at least the threshold) |
| rewrite_rate | 0.375 | share of emails | measured | evidence/timing_test_airtable_export.csv (edit_count above 0) |
| tokens_in_per_email | 4636 | tokens | estimate | token counts, n8n JSON + Airtable export |
| tokens_out_per_email | 345 | tokens | estimate | token counts, n8n JSON + Airtable export |
| n8n_exec_per_email | 2.375 | executions | computed | n8n/round2/spreekorb_email_workbench.json + rewrite_rate |

## Break-even note

- **Conservative:** break-even (cumulative value first exceeds cumulative cost): not within 36 months (month 38, extrapolated). To break even within 12 months this scenario needs 7.1 min saved per email (it has 2.3); within 36 months 2.4 min.
- **Expected:** break-even (cumulative value first exceeds cumulative cost): month 10. To break even within 12 months this scenario needs 4.1 min saved per email (it has 5.0); within 36 months 1.6 min.
- **High:** break-even (cumulative value first exceeds cumulative cost): month 6. To break even within 12 months this scenario needs 3.1 min saved per email (it has 8.1); within 36 months 1.4 min.

- Volume (expected case): break-even within 12 months needs 2,429 emails per month, within 36 months 929 (computed; the proxy volume is 3,017).
- The minutes needed come from the same model: total cost over the period divided by the value of one minute saved per email over the period (with the scenario adoption and ramp-up). Computed.
- The break-even depends mostly on the minutes saved and the adoption share, both still uncertain for trained agents. The pilot measures both before the rollout decision.

## Risk register

Scores converted from the earlier low / medium / high scale (low 2, medium 3, high 4); our assessment. Likelihood and impact run from 1 (lowest) to 5 (highest); Score = Likelihood x Impact. Category is the primary risk type (Regulatory, Technical, Ethical, Operational). Sorted by Score, highest first. Owners are roles, never names.

| Risk | Category | Likelihood (1-5) | Impact (1-5) | Score (L x I) | Mitigation | Owner | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R2 Wrong promises or missed escalation in the AI draft | Technical | 4 | 4 | 16 | A person reads and decides every draft; the guide flags critical cases (2 of 2 in the stress test); prompt v6 escalation fix next sprint (D5); code checks shown as flags; team guide 09 | Project lead | evidence/stress_test.md (H6, H7: 0 of 2 escalations in the draft); evidence/timing_test.md (S40: 12-hour promise, refund timing) |
| R5 GDPR: no DPAs signed, US transfers and regions not settled | Regulatory | 4 | 4 | 16 | No real data before DPAs with all 7 processors, EU regions (OpenAI EU project, Pinecone EU, Render EU, n8n EU) or SCCs with a transfer check, and the full DPIA review (D8); Airtable EU residency only on Enterprise Scale: decide | Data protection officer | compliance/gdpr_documentation.md (Third-party / cross-border transfers); compliance/dpia_draft.md |
| R1 Low adoption: agents do not use the tool ("need training") | Operational | 3 | 4 | 12 | Training before use (walkthrough + practice, costed upfront), team guide 09, voluntary pilot with one team, adoption tracked at team level (minimum group of 5) | Head of customer service | synthetic team pulse: 56% would use, "need training" top reason (24 answers), dashboard/dashboard_documentation.md; works agreement section 6 |
| R4 Model change: gpt-4o-mini is legacy, cohere-rerank-3.5 is deprecated and its successor returns different scores | Technical | 4 | 3 | 12 | budgeted migration + re-evaluation, model and prompt version logged per email (Airtable model field) | IT owner | https://docs.pinecone.io/models/cohere-rerank-3.5.md ; https://www.developersdigest.tech/models/gpt-5-4-mini ; this file, Ongoing costs |
| R6 Works council: the log is seen as performance monitoring | Ethical | 3 | 4 | 12 | Department level only, no agent name or ID, minimum group of 5 in the flow before real data (D6), works agreement signed before the pilot | Management and works council | knowledgebase/source/04_works_agreement_ai.md section 4; compliance/gdpr_documentation.md (P3) |
| R7 Savings not realised: freed time is not used as capacity | Operational | 3 | 4 | 12 | Decide upfront what the freed time buys (backlog, first response within 24 h, hard cases); track SLA and CSAT at team level in the pilot; no headcount claim | Head of customer service | this file, Quantified business value |
| R9 Real emails differ from the synthetic ones (and agents from lay testers) | Technical | 4 | 3 | 12 | Pilot re-measures time per email with agents in counterbalanced order; the 0.55 threshold stays provisional; more off-topic test emails before rollout | Project lead | evidence/timing_test.md (Limits); evidence/stress_test.md (threshold re-check) |
| R3 Product Support emails misrouted to Returns | Technical | 3 | 3 | 9 | Queue is a suggestion, the agent decides; v6 queue definitions and tie-break rule; optional "check queue" flag for damaged items | Project lead | evidence/product_support_analysis.md (2 of 5 Product Support held-out emails matched) |
| R10 App availability: the Render Free plan sleeps when idle | Technical | 3 | 3 | 9 | Production on Render Starter (costed, always on); login for all tabs before real use (GTM plan) | IT owner | app/mvp_documentation.md |
| R11 Provider rate limits: Cohere answered HTTP 429 "too many requests" 3 times under test load (cause to confirm, likely the trial key limit) | Technical | 3 | 3 | 9 | Production Cohere key; retry with backoff on the Cohere node; OpenAI and Cohere spending and rate limits monitored | IT owner | evidence/error_test.md |
| R8 Vendor price changes | Operational | 3 | 2 | 6 | AI cost x 10 sensitivity in this file; check prices before buying; OpenAI spending limit; yearly price review | IT owner | this file, Sensitivity |

### Heat map (likelihood x impact)

Rows: likelihood 5 to 1. Columns: impact 1 to 5. Each cell lists the risks with that score pair.

| Likelihood \ Impact | I1 | I2 | I3 | I4 | I5 |
| --- | --- | --- | --- | --- | --- |
| **L5** |  |  |  |  |  |
| **L4** |  |  | R4, R9 | R2, R5 |  |
| **L3** |  | R8 | R3, R10, R11 | R1, R6, R7 |  |
| **L2** |  |  |  |  |  |
| **L1** |  |  |  |  |  |
