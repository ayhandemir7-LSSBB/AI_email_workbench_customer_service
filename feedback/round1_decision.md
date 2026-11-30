# Round 1 decision (R1-08)

Date: 30 Nov 2026. Input: the instructor review in feedback/round1_feedback.md (provisional scores). The feedback quick fixes (card R1-09) are built in the same notebook: notebooks/R1-08_09_feedback.ipynb.

## Feedback summary
- Provisional score 84 of 100, plus up to 7 points for this decision file. Per rubric line: research 18/20, dashboard 21/25, POC + LangSmith 23/25, cost, timeline and documentation 14/15, submission and decision 8/15 plus the pending points.
- What works: every number has a source or a label, a person approves every draft and nothing is sent, the prompt is versioned and tested on a held-out set, and the cost case also shows when AI would not pay off.
- Dashboard: M4 shows different numbers in the screenshot, the documentation and the CSV. The M7 trust tile (30 drafts, 2.2 s, EUR 0.00035 each) is in the workbook but not on the dashboard. The number format, the empty pie source, the team labels and the old screenshot need fixing.
- Evidence is still thin: invented emails only, 20 in the final test, and the timing test was done by one person who also built the system. Priority seems unclear even for people, and Product Support routing is weak.
- Documentation: a few open notes were left, and the README needs a "Start here" so the core is easy to find.

## Decision: KEEP
UC1 (AI triage + reply drafts, a person approves) stays the core use case in Round 2.

Why: the Round 1 results show that the method works and is visible (synthetic emails only, see the limits in langsmith/monitoring_note.md):
- Held-out test (20 synthetic emails): queue match 85%, priority within one level 95%.
- Form checks (banned phrases, citations, language, length, sign-off, escalation) pass on 95 to 100% of the held-out drafts.
- 30 drafts traced in LangSmith at about 2.2 s and EUR 0.00035 each (EUR is an estimate; dashboard tile M7).
- Live n8n run: 10 seed emails got an AI draft, and a person set Approved, Edited or Rejected. Nothing was sent (board.md, R1-04).
- The feedback asks for more evidence and a clearer dashboard, not for another use case.

## Evolution for Round 2
- UC1 becomes an agent workbench (Gradio + n8n). The agent sees the email, the AI draft, then a step by step how-to guide with links to the ops tools. The guide comes from the 4 how-to PDFs (knowledgebase/05 to 08), found with Pinecone + Cohere. The agent approves, edits by prompt or rejects. Nothing is sent automatically.
- UC2 becomes a department review one-pager for business leads (Airtable to app + Notion).
- UC3 is pitched only, not built. It stays a team view (minimum group of 5) and needs works council agreement first.

## Round 2 focus
POC improvements:
- Timing test with 2 to 3 classmates as agents, with and without the AI draft, minutes per email.
- Hard-email stress set: angry customer, two requests in one email, mixed German and English, "see attachment".
- Read the misrouted Product Support emails. Priority is documented as a finding.
- Priority prompt v6 (example emails per priority level) moves to the GTM next sprint. Prompt v5 stays frozen.

MVP scope (one capability): the UC1 agent workbench, one email at a time: AI draft + how-to guide, then approve, edit by prompt or reject. The UC2 one-pager is a report next to the MVP, and UC3 is a pitch.

Compliance and ROI priorities:
- Compliance: synthetic emails only until the basics are in place. Pinecone and Cohere are new processors, so each needs a data processing agreement (DPA) and a transfer check, like OpenAI, n8n and LangSmith. Works council agreement and a DPIA come before real use. The "How to review an AI draft" guide supports AI literacy for staff (EU AI Act Art. 4).
- ROI: the payback depends on the manual time per email, which is still an estimate (main case 1.9 months, conservative case 9.9 months, cost_estimation/cost_analysis.md). The timing test with several people is the first step to firm it up.

## How each feedback point is handled

| Feedback point | Action | When |
|---|---|---|
| Open notes left in the research and data files | Closed with a fact already in the repo, or written as a decision; every change is listed in the R1-09 notebook | R1-09, now |
| Repo is large, the core is hard to find | README "Start here": 5 links in reading order | R1-09, now |
| Dashboard: M4 differs, M7 missing, number format, pie source, team labels, old screenshot | M4 retired (dropped Tobi data) and replaced by the measured trust tile; M7 on the dashboard; format, pie source, team labels and screenshot fixed (done 30 Nov) | Round 1 fix (Ayhan) |
| Timing test done by one person, who built the system | 2 to 3 classmates time emails with and without the AI draft | Round 2 |
| Priority unclear (human and intended labels agree on 14 of 20) | Documented as a finding; prompt v6 with example emails per priority level moves to the GTM next sprint; v5 stays frozen | GTM next sprint |
| Product Support queue match 0.4 (n=5) | Read the misrouted emails and check the overlap with Customer Service | Round 2 |
| Human edits as a learning loop | "What agents changed" section in the UC2 one-pager | Round 2 |
| Clean test set, one topic per email | Hard-email stress set (angry, two requests, mixed language, attachment) | Round 2 |
| One real example beats seven charts; "need training" is the top reason in the synthetic pulse | One example email > AI draft > human edit in the final deck; one-page "How to review an AI draft" guide for the team | Round 2 |
| Decision write-up missing | This file | R1-08, now |
