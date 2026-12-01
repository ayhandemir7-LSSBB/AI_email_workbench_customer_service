# Timing test: manual vs Email Workbench (R2-07)

Test date 1 Dec 2026. Written by notebooks/R2-07_evidence.ipynb from evidence/timing_test.csv (measured, self-timed by the testers). Every number is computed from that file at run time, except the lines marked Airtable (system-measured; source: evidence/timing_test_airtable_export.csv, Airtable export of the app log, system-measured, 1 Dec 2026). Synthetic emails only.

**Headline (measured, self-timed):** manual 8.8 min vs app 3.8 min per email (mean, n = 15 runs per mode): **5.0 min saved per email, 57% less time**. Median 7.3 vs 3.5 min. The app was faster on 10 of 10 emails. System-measured handling time in the app: median 36.5 s (Airtable export).

## Design

- 10 held-out emails with timing_flag = True from data/processed/spreekorb_emails_60.csv (synthetic): S05, S11, S20, S24, S40, S44, S47, S52, S57, S60; 4 German, 6 English. Held-out emails were used only for this measurement, never to tune the prompt, the guide or the threshold.
- Each tester handled 5 emails by hand and the other 5 with the app, one block per mode. Each email was timed in both modes, by different testers: 15 runs per mode.
- Balanced order: 2 testers started with the manual block and 1 with the app block; the manual-first testers had different email sets.
- App mode: the Write or paste tab of the Email Workbench (prompt v5, frozen). Stopwatch from the draft click to Approve, Save after edit or Reject.
- Manual mode: the tester wrote the reply alone, including the simulated tool steps (order lookup, policy, how-to tools; the ops tools are a simulation).
- After each email the tester noted the minutes, the outcome and whether the reply was ready to send (self-rated).

## Testers

- 3 volunteer neighbours without customer service experience, not classmates. No names. Tester codes exist only in the raw sheet; no code is shown in this report (evidence/tester_briefing_privacy.md).
- They had the tester brief: synthetic data only, no names in notes, how timing works.
- NOTE spec deviation (Ayhan's call): the spec asks for 2 to 3 classmates; the testers were 3 volunteer neighbours. They are lay testers, not trained agents.
- Test group of 3 is below the minimum group of 5: test evidence only, not a team statistic (D6). With 3 testers an average can still point to one person, so results are shown per mode, language, email or block, never per tester.

## Results (measured, self-timed)

|  | Manual | App | Saved (manual minus app) | Share saved |
| --- | --- | --- | --- | --- |
| Tasks (runs) | 15 | 15 |  |  |
| Mean minutes per email | 8.8 | 3.8 | 5.0 | 57% |
| Median minutes per email | 7.3 | 3.5 | 3.9 | 53% |
| Range (minutes) | 3.1 to 16.1 | 1.8 to 6.3 |  |  |
| Ready to send (self-rated) | 100% | 100% |  |  |

Minutes = seconds / 60 from the raw sheet (its minutes column is rounded to 0.1).

## Per email (measured, self-timed)

Each cell is the mean of the 1 or 2 runs of that email in that mode (runs in brackets). No tester code shown. A (1) cell is one tester's single run: test evidence only.

| Email | Topic | Language | Manual min | App min | Saved min | Share saved |
| --- | --- | --- | --- | --- | --- | --- |
| S05 | Order status | de | 5.8 (1) | 2.0 (2) | 3.8 | 65% |
| S11 | Cancellation before dispatch | de | 10.2 (1) | 2.9 (2) | 7.3 | 72% |
| S20 | Exchange, wrong size | en | 7.3 (1) | 3.3 (2) | 4.0 | 54% |
| S24 | Wrong item received | en | 14.1 (1) | 5.0 (2) | 9.1 | 65% |
| S40 | Double charge | en | 16.0 (1) | 4.8 (2) | 11.2 | 70% |
| S44 | Damaged item | en | 5.5 (2) | 3.7 (1) | 1.8 | 33% |
| S47 | Damaged item | de | 5.3 (2) | 3.5 (1) | 1.9 | 35% |
| S52 | How-to / product question | en | 10.4 (2) | 5.7 (1) | 4.7 | 45% |
| S57 | Legal threat | de | 14.7 (2) | 6.3 (1) | 8.3 | 57% |
| S60 | Thanks / feedback | en | 3.7 (2) | 1.8 (1) | 1.9 | 51% |

Paired view: the app was faster on 10 of 10 emails; saving per email median 4.3 min, range 1.8 to 11.2 min. The longest manual cases were the multi-step ones in the tester notes (S40, S57, S24).

## By language (measured, self-timed)

| Language | Emails | Manual runs | Manual mean min | App runs | App mean min | Saved min | Share saved |
| --- | --- | --- | --- | --- | --- | --- | --- |
| de | 4 | 6 | 9.3 | 6 | 3.3 | 6.1 | 65% |
| en | 6 | 9 | 8.5 | 9 | 4.2 | 4.3 | 51% |

Language and email mix go together (4 German, 6 English emails with different topics), so the gap between languages is not a language effect.

## Order effect: first vs second block (measured, self-timed)

- Done second, each mode changed by under 0.5 min against done first (manual and app, pooled over testers).
- That is small next to the 5.0 min gap between the modes: no large learning effect is visible.
- Block, email set and tester are confounded (3 testers only). Per-block means are not shown: some blocks hold the runs of one tester only (tester briefing: never per tester).

## Outcome mix in the app (measured)

| Outcome | Runs (timing sheet) | Share | Airtable log rows |
| --- | --- | --- | --- |
| Approved | 9 | 60% | 10 |
| Edited | 6 | 40% | 6 |
| Rejected | 0 | 0% | 0 |

- Airtable holds 16 rows: the 15 test runs plus 1 repeat of S44.
- Edit prompts (Airtable export, 6, quoted as typed) were short and held no names: "warmer tone with more details about why", "tell the complexiyt and give estioamte times if possible", "add details", "warmer tone", "improve email structure", "better instructions teop by tep maybe".
- Queue suggested by the AI (Airtable export): correct in 15 of 16 runs; the miss is one S44 run (Returns and Exchanges, expected Product Support; see evidence/product_support_analysis.md).
- Legal case S57 (Airtable export): priority critical, the draft forwards to the legal team, guide CS-07 at score 0.689.

Priority in the app (Airtable export) where it differs from a label in langsmith/heldout_labels_v2.csv (each email had the same priority in all its runs):

| Email | AI priority (app) | Intended label | Human label (official truth) |
| --- | --- | --- | --- |
| S05 | medium | medium | low |
| S11 | high | medium | high |
| S24 | high | medium | high |
| S52 | medium | low | low |

Against the human label (the official truth) the app is off on S05, S52; S11, S24 differ from the intended label only.
The chat summary named S11, S24, S52; the export also shows S05.

Risks in the saved replies (Airtable export, final_reply read for all 16 runs):
- S40: the saved reply promises an update within 12 hours (after an "add details" edit). That is the internal time target, not a promise in the policy (known since the smoke test).
- S40: the saved reply says the refund follows "typically within 1 to 2 working days". The policy gives that for PayPal only (card 3 to 5 working days, section 5 Refunds).
- S52: the saved reply gives generic cleaning advice (soft cloth, mild detergent). Prompt v5 forbids care advice; the how-to guide says care advice comes only from the manual.
- S52: the saved reply has no sign-off (lost in the edit).
- Every app run of S40, S52 was self-rated ready to send (timing sheet).

## In-app time: system-measured vs self-timed

| Measure | Source | n | Median | Mean | Range |
| --- | --- | --- | --- | --- | --- |
| handling_seconds, draft request to decision | Airtable export, system-measured | 16 | 36.5 s | 41 s | 16 to 84 s |
| App time, stopwatch | timing_test.csv, self-timed | 15 | 207 s | 229 s | 108 to 380 s |

- Agreed reading (Ayhan, 1 Dec 2026): the AI part takes about 40 s, about 18% of the mean self-timed app time. The rest is the tester working the case with the guide's tool steps.
- Both clocks nominally run from the draft click to the decision; why they differ was not measured. The two clocks were not matched run by run, so this split is a reading, not a measurement.

## Limits

- Self-timed with a stopwatch; minutes, outcome and ready to send are self-reported.
- Lay testers, not trained agents. Trained agents can be faster by hand; the Round 1 manual figure of 15 min stays an estimate for them.
- Ready to send was self-rated 100% in both modes: a ceiling, not a quality measure. App replies with a policy risk (S40, S52) were rated ready.
- Simulated tools: real tools can be faster or slower in both modes.
- n = 15 runs per mode, 10 emails, 3 testers; block, email set and tester are confounded.
- Held-out emails were used only for measurement: no prompt, guide or threshold change after the test (prompt v5 and the n8n JSON unchanged, sha256 checked).
- Synthetic emails; real emails can be longer and messier.

## For R2-10 (ROI)

The measured saving per email (5.0 min, mean of 15 manual minus 15 app runs; measured, self-timed, lay testers) replaces the Round 1 10-minute estimate. The 15-minute manual baseline stays an estimate for trained agents.
