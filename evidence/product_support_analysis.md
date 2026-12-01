# Product Support misroutes (R2-07)

Source: the official held-out run of prompt v5 in LangSmith (experiment heldout-v5-489260bd, 20 synthetic held-out emails), read from the saved output of notebooks/R1-05_langsmith.ipynb (cell r105-12); labels from langsmith/heldout_labels_v2.csv (human label = official truth); email texts from data/processed/spreekorb_emails_60.csv. Written by notebooks/R2-07_evidence.ipynb. Synthetic data.

**No prompt change now.** Prompt v5 stays frozen (D5). The fix below is for the v6 sprint.

## Result (measured, held-out, n = 5 Product Support emails)

Queue match for Product Support: 2 of 5 (as in langsmith/monitoring_note.md). All 3 misroutes went to Returns and Exchanges. Emails from other queues sent to Product Support: 0.

| Email | Topic | Language | Human label | Intended label | AI queue (v5) | Match |
| --- | --- | --- | --- | --- | --- | --- |
| S16 | Return request | en | Product Support | Returns and Exchanges | Returns and Exchanges | no |
| S44 | Damaged item | en | Product Support | Product Support | Returns and Exchanges | no |
| S47 | Damaged item | de | Product Support | Product Support | Returns and Exchanges | no |
| S51 | How-to / product question | de | Product Support | Product Support | Product Support | yes |
| S52 | How-to / product question | en | Product Support | Product Support | Product Support | yes |

## Why, email by email (each email read in full)

### S16, Return request (en): label disagreement, not a clear model error

- The email says: "request a return", "did not meet my expectations", "timeline for processing the return". No damage, defect or how-to question.
- AI: Returns and Exchanges, the same as the intended label. Human label: Product Support, priority critical, note "avoid return".
- Reading of the note: the human label is a business choice (try product help before a return), not something the text says. The labelling rule needs a decision before v6; the v5 labels stay as they are.

### S44, Damaged item (en): wording overlap with returns

- The email says: "arrived damaged", "request a replacement", "how to return the damaged product", "smooth return process".
- Two requests, and the second one is in return words. Prompt v5 says "If two queues fit, pick the one whose team can solve the main request", so the model read the return as the main request.
- Right handling (PS-01, Policy 6): photos first, the team lead decides, and "Do not ask the customer to send the item back before the team lead decides." Product Support owns the case even when the customer asks for a return.

### S47, Damaged item (de): damaged item vs return

- The email says: "beschädigt angekommen", "Ich bin mir nicht sicher, was ich jetzt tun soll". No return words at all, and it still went to Returns and Exchanges.
- Cause: the v5 Product Support definition names "defects or technical problems" but never "damaged" or "arrived broken"; Returns names "wrong item received". Policy 6 is titled "Damaged, faulty or wrong items" and holds the rule "Wrong item delivered: Spreekorb sends a free return label". A damaged item has no clear home, and the model joins it to returns.
- Same pattern in the dev set: S43 (Damaged item, de, tuning split) went to Returns and Exchanges (R1-05 cell r105-09).

## Common cause

1. Prompt v5 names no queue for "damaged on arrival".
2. Policy 6 puts damaged items and wrong items (a Returns case) in one section.
3. A damaged-item email can also ask for a return, refund or replacement (S44), and then the return words dominate.

## Today's app runs (1 Dec 2026, Airtable export)

- S44 ran 2 times in the app: Product Support (guide PS-01 at 0.909); Returns and Exchanges (guide PS-01 at 0.882). It is the only queue miss in 16 runs. The misrouted run still got the Product Support guide, so the guide caught the wrong queue.
- S47 went to Product Support in the app (it went to Returns and Exchanges in the held-out run).
- So these borderline emails do not route the same way every run (temperature 0.2; pasted input).
- Same pattern in the stress set: H3 (broken lamp, mixed language) went to Returns and Exchanges, but the guide still picked PS-01 (evidence/stress_test.md).

## Impact today

- The queue is a suggestion and the agent decides. In H3 the guide found the right procedure despite the wrong queue.
- In a real setup a wrong queue sends the case to the wrong team, and the Returns steps (return label) contradict PS-01 (no return before the team lead decides).

## Fix for the v6 sprint (no prompt change now)

1. Product Support definition: add "item arrived damaged or broken (PS-01), defective after use (PS-02), missing parts (PS-04), safety concern (PS-06)".
2. Returns and Exchanges definition: add "change of mind or wrong size; not for damaged or defective items".
3. Tie-break rule: "If the item is damaged, broken or defective, choose Product Support, even when the customer also asks for a return, refund or replacement."
4. One example of a damaged item with return wording, taken from the tuning split only (for example S43), never from the held-out set.
5. Decide the labelling rule for S16-type emails ("did not meet my expectations"): Product Support first or Returns. Write it down before the v6 held-out run.
6. Test: dev run on tuning emails (3 runs each for the damaged-item emails, to see if routing is stable), then one held-out run heldout-v6 on all 20, compared with v5 (Product Support 2 of 5). S44 and S47 are no longer clean test cases for v6 (see Limits).
7. Optional safety net (own app/n8n card): if the email says damaged, broken, beschädigt or kaputt and the AI queue is Returns, show "Check queue: damaged items go to Product Support (PS-01)".

## Limits

- n = 5 Product Support held-out emails, one run each: anecdotal, not a rate.
- The held-out labels are one person's labels; S16 shows that the queue is partly a judgement call.
- Held-out hygiene: fixes 1 to 3 were written after reading the held-out misroutes S44 and S47 (backed by S43 from the tuning split). In heldout-v6, report S44 and S47 as no longer clean, or add fresh held-out damaged-item emails.
- Synthetic emails.
