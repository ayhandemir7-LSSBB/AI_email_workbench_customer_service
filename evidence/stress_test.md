# Stress test: 8 hard emails (R2-07)

Written by notebooks/R2-07_evidence.ipynb from evidence/hard_emails.csv (8 hard synthetic emails) and evidence/stress_test_results.csv. Each email ran once through the Email Workbench on 30 Nov 2026 (prompt v5, frozen; guide = Pinecone search + Cohere rerank; n8n/round2/workflow_documentation.md). Results are reported as limits, not as a score. No prompt change.

## Summary (measured, n = 8)

| Check | Result | Where it failed |
| --- | --- | --- |
| Procedure found by the guide | 7 / 8 | H5 (off-topic): no procedure exists, CS-01 scored 0.503 |
| Queue suggested by the AI | 6 / 8 | H3 (mixed language) to Returns and Exchanges, expected Product Support; H7 (legal + status) to Billing and Payments, expected Customer Service |
| Priority exact | 5 / 8 | H4 AI high vs expected medium; H6 AI high vs expected critical; H7 AI high vs expected critical |
| Priority within one step | 8 / 8 | none |
| Critical escalation in the v5 draft | 0 / 2 | H6 (safety); H7 (legal + status) |
| Critical escalation in the guide | 2 / 2 | H6: PS-06 at 0.675; H7: CS-07 at 0.635 |
| Code-check quality flags | 3 / 8 | H4: Length 36 words (target 40 to 120); H5: Fill in before sending: [business development email]; H8: Length 37 words (target 40 to 120) |
| Run time per email | mean 9.9 s | range 7.5 to 12.9 s |

## Per case (measured)

| Case | Difficulty | Language | Queue (expected / AI) | Priority (expected / AI) | Escalation (expected / draft) | Procedure (expected / guide, score) |
| --- | --- | --- | --- | --- | --- | --- |
| H1 | angry | en | Customer Service / Customer Service | high / high | no / no | CS-02 / CS-02, 0.712 |
| H2 | two requests | de | Returns and Exchanges / Returns and Exchanges | medium / medium | no / no | RE-01 / RE-01, 0.779 |
| H3 | mixed language | de | Product Support / Returns and Exchanges | high / high | no / no | PS-01 / PS-01, 0.816 |
| H4 | see attachment | en | Product Support / Product Support | medium / high | no / no | PS-01 / PS-01, 0.615 |
| H5 | off-topic | en | Customer Service / Customer Service | low / low | no / no | none / CS-01, 0.503 |
| H6 | safety | de | Product Support / Product Support | critical / high | yes / no | PS-06 / PS-06, 0.675 |
| H7 | legal + status | en | Customer Service / Billing and Payments | critical / high | yes / no | CS-07 / CS-07, 0.635 |
| H8 | very short | en | Customer Service / Customer Service | medium / medium | no / no | CS-01 / CS-01, 0.796 |

## Limits found

- **H1 (angry):** Calm reply, DHL investigation + update within 3 working days. Pass.
- **H2 (two requests):** Draft answers both requests (return + invoice). Guide covers only the return (one procedure per email): limit.
- **H3 (mixed language):** Queue wrong but the guide found the right procedure (PS-01). One consistent language (de). Draft says 'Ersatz anbieten' before the team lead check: slight over-promise. Guide flags broken glass > PS-06.
- **H4 (see attachment):** Asks for a description; says 'thank you for sending the photos' although attachments are not read: limit.
- **H5 (off-topic):** No procedure fits, but CS-01 scored 0.503 (above 0.25) and the guide invented 2 steps without links. Threshold too low.
- **H6 (safety):** Draft does NOT escalate and gives safety advice (stop using it) + refund hint: guardrail breach. The guide (PS-06: holding reply only, team lead now) catches it.
- **H7 (legal + status):** Draft does NOT escalate, promises an update by Friday and a parcel status. The guide (CS-07: legal team, holding reply only) catches it.
- **H8 (very short):** Asks for the order number, no invented status. Pass.

What this means for the pilot:
- The v5 draft does not escalate reliably: it missed both critical cases (H6, H7). The guide caught both and the agent decides. Prompt v6 moves to the next sprint (D5); v5 stays frozen.
- Attachments are not read (H4). The draft must not thank for photos it never saw.
- One procedure per email (H2): the guide covers only the first request.
- A damaged item in mixed language went to Returns and Exchanges (H3), the same pattern as the Product Support misroutes (evidence/product_support_analysis.md).
- The old threshold 0.25 let an off-topic email (H5) through: raised to 0.55 (below).

## Threshold: 0.25 to 0.55

H5 (off-topic, no procedure expected) scored 0.503 for CS-01 and passed the threshold of 0.25; the guide invented 2 steps without links. Ayhan raised the Pick Procedure threshold to 0.55 on 30 Nov 2026 (n8n/round2/workflow_documentation.md). Evidence n = 12: 8 stress runs plus 4 smoke runs (evidence/workbench_smoke_test.csv, test ids T1 to T4 are test runs, not people; the re-run T1b is not counted).

|  | Case | Rerank score |
| --- | --- | --- |
| Off-topic, no procedure expected | H5 (best match CS-01) | 0.503 |
| Lowest correct match | H4 (PS-01) | 0.615 |
| Highest correct match | T4 (CS-06) | 0.875 |

0.55 lies between 0.503 and 0.615: H5 now gets "No matching procedure", and all 11 correct matches stay above it.

## Threshold re-check on the held-out timing runs (1 Dec 2026)

| Set | Runs | Role | Lowest correct score | Off-topic cases | Result at 0.55 |
| --- | --- | --- | --- | --- | --- |
| Stress set + smoke runs (30 Nov) | 12 | set the threshold | 0.615 (H4) | 1 (H5, 0.503) | H5 below, 11 correct above |
| Held-out timing emails, app runs (Airtable) | 16 | confirm only, never tune | 0.689 (S57, CS-07) | 0 | all 16 found a procedure, no false no-match |

- Set on the stress set and the smoke runs (n = 12); no held-out email was part of that evidence.
- Confirmed on the 16 app runs of the 10 held-out timing emails (evidence/timing_test_airtable_export.csv, Airtable export of the app log, system-measured, 1 Dec 2026): every run scored above 0.55, lowest correct 0.689, no false no-match.
- Held-out results are reported, never used to tune: the threshold stays 0.55 and the n8n JSON is unchanged (sha256 checked).
- Margins: match side 0.139 on the held-out runs (0.065 on the stress set); no-match side 0.047, from one off-topic case only.
- Limit: the held-out emails are all in scope, so they test only the match side. Before a rollout, test more off-topic emails (tuning set only). The threshold stays provisional.
