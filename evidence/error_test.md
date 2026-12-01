# Error tests: deliberate failures on the live workflow (R2-09 follow-up)

Written by notebooks/R2-09_error_tests.ipynb from `evidence/error_test_log.csv` (9 rows exported from the Airtable Errors table on 1 Dec 2026, each matched to a Review queue row by lock time). Synthetic emails only. Counts are computed from the CSV; facts not in the CSV are marked "observed".

## Purpose
Show that a failed run is caught and does no harm: the admin gets the error, the agent gets a reference code, a saved draft is not lost and nothing reaches a customer. Before this test the error path was built but unproven: the Errors table held no rows (`app/mvp_documentation.md`, Error handling).

## Method
- When: 1 Dec 2026, session 15:02 to 15:18 Berlin time; logged failures from 15:02:58 to 15:16:54.
- How: one credential broken at a time in n8n (OpenAI chat, OpenAI embeddings, Cohere, OpenAI for the guide), one synthetic email run through the Email Workbench, credential restored before the next test. Plus one /save call with a non-existent record_id.
- Where: the live n8n workflow Spreekorb Email Workbench, with its Error workflow Spreekorb Error Handler. The Render app and its settings were not touched.
- Data: synthetic emails only (S ids from the 60 synthetic Spreekorb emails); no real customer data.
- Read-back: each failure read from Airtable Errors and matched to its queue row by lock time (the Errors table stores no email id). Key fragments in error messages are replaced by [masked key] in the CSV.

## Results per test (measured, n = 9 logged failures)
| Test | Failed node | Runs | Expected | Actual | PASS/FAIL |
| --- | --- | --- | --- | --- | --- |
| /save with a non-existent record_id | Get Email (save) | 1 | Logged with a reference code; no row changed | 1 of 1 logged (SPK-ERR-4458); Error Handler logged it; no row changed | PASS |
| OpenAI chat credential broken | Triage + Draft | 1 | Logged; fails before the draft, nothing saved; row released after 30 min | 1 of 1 logged (SPK-ERR-4461); emails S05; Failed before the draft: no draft saved, row stays In progress (released after 30 min) | PASS |
| OpenAI embeddings credential broken | Search How-to | 2 | Logged; draft kept (saved before the failure) | 2 of 2 logged (SPK-ERR-4464, SPK-ERR-4466); emails S07, S08; Draft saved before the failure (processed_at set, no guide); Draft saved before the failure | PASS |
| Cohere API key broken | Cohere Rerank | 1 | Logged; draft kept (saved before the failure) | 1 of 1 logged (SPK-ERR-4469); emails S09; Draft saved before the failure | PASS |
| Cohere rate limit (HTTP 429) | Cohere Rerank | 3 | Not a planned test. Logged; draft kept | 3 of 3 logged (SPK-ERR-4471, SPK-ERR-4473, SPK-ERR-4477); emails S02, S60, S11; Draft saved before the failure | PASS |
| OpenAI guide credential broken | Write Guide | 1 | Logged; draft kept (saved before the failure) | 1 of 1 logged (SPK-ERR-4475); emails S01; Draft saved; search and rerank passed, guide LLM failed | PASS |

### Count per failed node
| Failed node | Runs |
| --- | --- |
| Cohere Rerank | 4 |
| Search How-to | 2 |
| Get Email (save) | 1 |
| Triage + Draft | 1 |
| Write Guide | 1 |
| Total | 9 |

### Count per label
| Label | Runs |
| --- | --- |
| deliberate test | 6 |
| observed during tests, cause to confirm | 3 |
| Total | 9 |

### Recovery in the same session (observed, not in the CSV)
| Email | What happened |
| --- | --- |
| S57 | Reused its saved draft and guide on the next run: no new AI call |
| S53, S54 | Ran clean end to end after the keys were restored |

## What it proves
- **Error workflow linked and working:** 9 of 9 failures reached Spreekorb Error Handler and wrote a row to Airtable Errors.
- **Reference codes:** 9 of 9 rows carry SPK-ERR-<execution id> matching their own execution id, so an agent's code leads the admin to the exact run.
- **Draft saved before later failures, reused on retry:** in 7 of 7 failures after Save Draft (Search How-to, Cohere Rerank, Write Guide) the draft was kept (processed_at set, no guide). A retry reuses it without a second draft call (S57, observed). The one failure at Triage + Draft saved nothing; that row stays In progress and is released after 30 minutes.
- **Nothing sent to a customer:** the workbench has no automatic send; every reply needs an agent's decision. A failed run stops before the agent sees a draft, and the failed /save changed no row.

## Findings
1. **Cohere HTTP 429 under test load.** 3 of 9 failures (S02, S60, S11) were Cohere Rerank answering "too many requests" with a valid key. Observed during the tests, cause to confirm (likely the limit of the trial key). Before the pilot: a production Cohere key, retry with backoff on the Cohere node (n8n Retry On Fail with a wait between tries), and OpenAI and Cohere spending and rate limits monitored. Added to the risk register as R11 (`strategy/roi_risk_assessment.md`).
2. **Masked key fragments in OpenAI error messages.** The OpenAI 401 message quotes a masked fragment of the key. So the Errors table stays admin only, the error message is cut to 300 characters, and exports such as this CSV keep only [masked key].
3. **Misleading message for a wrong record_id.** Airtable answers a non-existent record_id with "Forbidden - perhaps check your credentials?", which reads like a credential problem. The admin checks the record_id first.

## App-level tests (not in the CSV)
| Test | Expected in the app | Result | Status |
| --- | --- | --- | --- |
| Wrong webhook secret | Friendly error, terminal shows only the HTTP code | "Something went wrong, please try again."; terminal: HTTP 403 (30 Nov 2026) | observed |
| Timeout (no answer within 90 s) | Friendly error, buttons unlock | | not run |
| Wrong webhook URL | Friendly error, terminal: HTTP 404 | | not run |
| Workflow offline (not published) | Friendly error, terminal: HTTP 404 | | not run |

## Limits
- One session, one tester, 9 logged failures; each failure type ran 1 to 3 times. Not a load test.
- Synthetic emails only; credentials broken on purpose, not real outages.
- The cause of the Cohere 429 is not confirmed.
- Matching to queue rows by lock time, not by an id stored in the Errors table.
- The recovery runs (S57, S53, S54) were observed in Airtable, not exported in the CSV.
- Not tested: the Error Handler itself failing (for example Airtable down; then nothing is logged), and the app-level timeout, wrong URL and offline cases.
