# Timing test: how results are reported and your data

For the classmates who test the Spreekorb Email Workbench (card R2-07). Ayhan pastes this text into the tester briefing sheet, under the rules that are already there.

**Purpose:** measure how long a reply takes by hand and with the Spreekorb Email Workbench. Synthetic test emails only, no real personal data.

## How results are reported
- Handling time is stored per email, without your name.
- Results are reported only as totals and averages per mode (manual, app) and per language, across all testers. Never per tester.
- Your tester code (T1 to T3) is used only in the raw sheet, to pair your manual and app runs. It is not shown in any result.
- With 2 to 3 testers, an average can still point to one person. Your data is pseudonymous (code, no name), not anonymous. The results are test evidence only, not a team statistic.

## Your data
1. **What is stored.** In the app, per email: the email text you paste, the AI draft, your edit instructions, your final reply, your reject reason, your guide feedback, time stamps and the handling time in seconds. If a run fails: an error message (it can quote email text). In the sheet: your tester code and your minutes per email.
2. **Where.** Airtable (US region), the n8n instance of Ironhack (region not confirmed), OpenAI (draft, rewrites, search embeddings and the notes for the department review), Cohere (search text built from the email subject, the AI reason and the draft) and Notion (department review page; its AI themes can quote your notes, so never type names). The app runs on Render (EU region).
3. **Who sees it.** Ayhan sees the raw data. The capstone repo, the slides and the department review numbers show totals and averages only. The list of who is T1, T2 and T3 stays with Ayhan and is never put in the repo.
4. **How long.** Until 31 Dec 2026. Then Ayhan deletes the test rows and error rows in Airtable, the n8n run data of those runs, any department review page made during the test and the sheet. OpenAI and Cohere can keep the text for up to 30 days on their side.
5. **Your choice.** Taking part is voluntary. You can stop at any time, or ask Ayhan to see or delete your rows.
