# Dashboard documentation: R1-03

Title of the dashboard: Email customers are our least satisfied: AI drafts, human-approved, can close the gap

Subtitle: Spreekorb is an invented company. Tiles marked SYNTHETIC use made-up numbers. Every AI draft is approved by a person before it is sent.

Tableau Public link: https://public.tableau.com/app/profile/ayhan.demir/viz/SpreekorbemailCSAIdraftshuman-approved/Dashboard1#2

Workbook: dashboard/dashboard.twbx

Screenshot: dashboard/screenshots/dashboard.png
![Spreekorb email CS dashboard](screenshots/dashboard.png)

Shopzilla is a public dataset used as proxy data (M1, M2, M5). Tobi-Bueck was the source of the old M4 tile, which is retired (see M4). The market figures in M3 are cited (eDesk, Netomi 2020), see Sources.

## Sources
- Shopzilla (Kaggle): https://www.kaggle.com/datasets/ddosad/ecommerce-customer-service-satisfaction
- Tobi-Bueck (Hugging Face; retired M4 only, not on the dashboard): https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets
- eDesk (German shopper expectation, 24 h): https://www.edesk.com/de/blog/5-wesentliche-strategien-fuer-eine-effizientere-bearbeitung-von-kundenanfragen-im-online-handel-deutscher-markt/
- Netomi 2020 (e-commerce market average, 17.3 h): https://ai.netomi.com/hubfs/Content%20Library/customerservice-benchmarkreport-ecommerce.pdf
- langsmith/monitoring_note.md (held-out experiment heldout-v5-489260bd) and langsmith/trace_summary.csv (R1-05): sources of M7
- research/sector_research.md (KPI baseline) and research/use_cases.md

## Metrics
Tags: A problem, B use case, C trust. The CSV files are in dashboard/data/. M1 to M6 are computed from data/processed when the notebook R1-03_dashboard_prep runs. m7_human_in_loop.csv holds the 6 values of the M7 trust tile (30 Nov 2026), copied from langsmith/monitoring_note.md and langsmith/trace_summary.csv. dashboard/data/dashboard_all.csv stacks the R1-03 metric rows in one table (columns: metric, dim, series, value, unit, n, count_text, label, shown, highlight, synthetic, sort_order, source). It still holds the retired M4 rows and the earlier 3-value M7 rows; the dashboard does not show them.

### M1 (A) Email CSAT vs other channels
- Headline: Email customers are the least satisfied: 73.5% give 4-5 vs 82.7% on Inbound and 83.2% on Outcall
- Chart type: Bar chart, one bar per channel, Email highlighted, label the percent
- Source: Shopzilla (Kaggle https://www.kaggle.com/datasets/ddosad/ecommerce-customer-service-satisfaction), computed from shopzilla_contacts_clean.csv
- Synthetic label: No (public proxy data, different company)
- CSV file: dashboard/data/m1_csat_by_channel.csv

### M2 (A) Email CSAT by category
- Headline: Cancellation emails have the lowest satisfaction: only 60.9% give 4-5 (n=64) vs 73.5% for all email
- Chart type: Horizontal bars sorted by volume, show n in the label, filter shown = True
- Source: Shopzilla (Kaggle https://www.kaggle.com/datasets/ddosad/ecommerce-customer-service-satisfaction), computed from shopzilla_email_clean.csv
- Synthetic label: No (public proxy data)
- CSV file: dashboard/data/m2_email_csat_by_category.csv

### M3 (A) SLA gap: today vs target vs market
- Headline: SYNTHETIC: Spreekorb answers emails in a median of 31 h; customers expect 24 h
- Chart type: Bullet or bar chart in hours with a reference line at 24 h; colours for today, target, market; touch time (minutes) as a separate small tile
- Source: research/sector_research.md KPI baseline; eDesk https://www.edesk.com/de/blog/5-wesentliche-strategien-fuer-eine-effizientere-bearbeitung-von-kundenanfragen-im-online-handel-deutscher-markt/; Netomi 2020 https://ai.netomi.com/hubfs/Content%20Library/customerservice-benchmarkreport-ecommerce.pdf; touch time: cost_estimation/cost_analysis.md (R1-06 timing test)
- Synthetic label: Yes for the Spreekorb-today rows (synthetic); target is target (proposed); market rows are cited (eDesk, Netomi 2020)
- CSV file: dashboard/data/m3_sla_gap.csv

### M4 (B) UC1 triage opportunity (retired)
- Retired 30 Nov 2026: its data (Tobi-Bueck tickets) was dropped in R1-02b (0 of 50 fit Spreekorb); not on the dashboard. Replaced by the trust tile.
- Source of the reason: data/README.md (R1-02b section; Ayhan manual review, not a sourced figure).
- CSV file: dashboard/data/m4_triage_mix.csv (retired, kept for traceability; history only, not current)

### M5 (B) UC3 team view: email CSAT per team
- Headline: Email satisfaction ranges from 42.4% to 88.5% across 36 teams: a coaching signal, not a scorecard
- Chart type: Dot plot of CSAT per team in alphabetical order, filter shown = True
- Source: Shopzilla (Kaggle https://www.kaggle.com/datasets/ddosad/ecommerce-customer-service-satisfaction), computed from shopzilla_email_clean.csv; teams have at least 5 distinct agents per team-month (group_ok)
- Synthetic label: No (public proxy data); team labels are pseudonyms that change on every R1-02 run
- CSV file: dashboard/data/m5_team_email_view.csv

### M6 (C) AI adoption pulse (trust)
- Headline: 56% would use the AI draft assistant; 'need training' is the most common reason (24 answers, synthetic)
- Chart type: Two tiles: Yes/No donut plus a bar chart of reasons (why_category)
- Source: data/processed/synthetic_team_pulse.csv
- Synthetic label: Yes (SYNTHETIC, made up, not Spreekorb staff)
- CSV file: dashboard/data/m6_ai_pulse.csv

### M7 (C) Trust evidence (measured)
- Headline: Trust evidence (measured): on 20 held-out synthetic emails the AI matches the human label for the queue in 85% and for the priority within one level in 95% (exact: 70%); 30 drafts traced at 2.2 s and EUR 0.00035 each (EUR estimate)
- Chart type: One panel with the 6 values in one row (measure as columns, value as text), source line under the title
- Values (dashboard/data/m7_human_in_loop.csv, one row per value):

| Value | Shown on the tile | Source | Label |
|---|---|---|---|
| Queue correct | 85% | langsmith/monitoring_note.md (held-out experiment heldout-v5-489260bd, 20 synthetic emails vs human labels, R1-05) | measured |
| Priority within one level | 95% | langsmith/monitoring_note.md (held-out experiment heldout-v5-489260bd, 20 synthetic emails vs human labels, R1-05) | measured |
| Priority exact | 70% | langsmith/monitoring_note.md (held-out experiment heldout-v5-489260bd, 20 synthetic emails vs human labels, R1-05) | measured |
| AI drafts traced in LangSmith | 30 | langsmith/trace_summary.csv (R1-05) | measured |
| Average seconds per draft | 2.2 s | langsmith/trace_summary.csv (R1-05) | measured |
| Average cost per draft | EUR 0.00035 | langsmith/trace_summary.csv (R1-05) | measured; EUR estimate (converted from USD) |

- Source: langsmith/monitoring_note.md (held-out experiment heldout-v5-489260bd) for queue correct, priority within one level and priority exact; langsmith/trace_summary.csv (R1-05) for drafts traced, seconds and cost
- Synthetic label: No, measured: R1-05 LangSmith held-out and timing runs of gpt-4o-mini on invented (synthetic) Spreekorb emails; dev runs not counted. The EUR cost is an estimate (USD x 0.9123, tradingview.com USDEUR, 27 Nov 2026).
- CSV file: dashboard/data/m7_human_in_loop.csv

## Notes on hidden values and labels
- M4: dashboard/data/m4_triage_mix.csv is retired, kept for traceability (not on the dashboard; its numbers are not current).
- M2: 4 categories hidden (n<30). Only the top 8 categories by volume (n of at least 30) are shown. Hidden rows stay in the CSV with n and a blank value (shown = False).
- M5: 3 teams hidden (n<30). Hidden rows stay in the CSV with n and a blank value (shown = False).
- M5: the minimum of 5 distinct agents per team-month was asserted in R1-02 before names were dropped (flag group_ok). This card relies on that flag. No names are shown.
- M5: a team view needs works council (Betriebsrat) agreement and a DPIA before real use (see data/README.md).
- M3: Touch time is minutes, customer wait is hours: emails wait in an unprioritised queue. Touch time per email: 15 min manual (estimate (Ayhan, R1-06)) and 5 min with the AI draft (measured (self-reported average, Ayhan, R1-06; done second, learning bias)), from cost_estimation/cost_analysis.md (R1-06 timing test).
- M6: counts under 5 are shown as <5.
- M7: queue correct, priority within one level and priority exact are the held-out results in langsmith/monitoring_note.md (experiment heldout-v5-489260bd, 20 synthetic emails vs Ayhan's human labels). Drafts traced, seconds and cost come from langsmith/trace_summary.csv: drafts traced = sum of n, seconds per draft = n-weighted mean of avg_latency_s, cost per draft = total cost in EUR / drafts, rounded on the tile. 20 held-out emails is a small synthetic test set (limits in langsmith/monitoring_note.md).

## Story order: Chleo understands in 2 minutes
1. M1 (A): the problem: email customers are the least satisfied.
2. M2 (A): where it hurts inside email.
3. M3 (A): the SLA gap, clearly labelled synthetic.
4. M7 (C): trust evidence (measured): how often the AI matches the human label for queue and priority on 20 held-out synthetic emails, and the time and cost per draft (EUR estimate). A person approves every draft.
5. M6 (C): trust: how the team feels about AI (synthetic).
6. M5 (B): team view, last: a coaching signal, not a scorecard.

M4 is retired and not on the dashboard (see M4).

## Tableau build steps (beginner-friendly)
1. Open Tableau Public. Choose Connect > Text file and open dashboard/data/dashboard_all.csv. Add dashboard/data/m7_human_in_loop.csv as a second data source.
2. Set File > Workbook Locale to English, so numbers show a decimal point (83.2%, not 83,2%).
3. Make one sheet per metric on the dashboard: M1, M2, M3, M5, M6, M7. M4 is retired: no sheet. For M2 and M5 filter shown = True.
4. M7: put measure on Columns and value as text, so the 6 values sit in one row, each with its unit.
5. Put the headline of each metric into the sheet title. Use the text exactly as written above.
6. Create a new Dashboard. Drag the sheets in story order. Use a wide layout (for example 1200 x 900).
7. Put a SYNTHETIC badge on M3 and M6, the word "measured" on M7 (EUR estimate on the cost value), and a source footer on every tile (source text and CSV name), the M6 pie included.
8. Label the M3 target as target (proposed) and the market values with their source (eDesk, Netomi 2020).
9. Add the title and the subtitle above as text boxes at the top.
10. Save the packaged workbook as dashboard/dashboard.twbx (File > Save As, packaged workbook).
11. Publish: File > Save to Tableau Public (link above).
12. Take a screenshot into dashboard/screenshots/dashboard.png (embedded above).

## 2-minute test (Ayhan ticks)
Ask Chleo (or a colleague playing Chleo) to look at the dashboard for 2 minutes without help.
- [ ] She can say what the problem is (email customers are the least satisfied, first response is slow).
- [ ] She can say why it is worth solving (the gap to the target and the market).
- [ ] She sees where each number comes from (source footer on every tile).
- [ ] She can tell which tiles are synthetic (M3, M6) and which tile is measured (M7).
- [ ] She sees that a person approves every AI draft (see the subtitle and the M7 trust tile).
- [ ] The team tile reads as a coaching signal, not a scorecard.

Result: Test run 27 Nov 2026 (earlier layout, with the old M4 tile): 1 non-technical tester, 5 of 6 passed; fixed: SYNTHETIC badge on M4 made larger. Re-test on the 30 Nov layout: not run yet (Ayhan ticks the boxes above).
