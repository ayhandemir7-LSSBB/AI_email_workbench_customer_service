<!-- DRAFT: teacher review before sending -->
Hi Ayhan,

Here is your **Round 1 feedback** for the capstone, line by line from the rubric. The scores are provisional. The last 7 points come after you write your decision file.

| # | Rubric line | Points | Your score | What is good | What can be improved |
|---|---|---|---|---|---|
| 1 | Research, use cases, opportunities & risks | 20 | **18** | Very specific sector and size. Every number has a source or a label (real, synthetic, estimate). Three use cases that fit a large company, and clear risks with mitigations. | A few notes still say "source to add" or "to confirm". Close them or remove them. |
| 2 | Dashboard (communication layer) | 25 | **21** | A clear story for Chleo: problem → AI → trust. SYNTHETIC badges, sources on the tiles, and you tested it with a non-technical person. | Tile M4 shows different numbers in the screenshot, the documentation and the CSV, so please make them the same. Your M7 tile (30 drafts, 2.2 s, €0.00035 each) is in the workbook but not on the dashboard: add it, it is your trust evidence. Fix the number format (83,200 → 83.2%), the empty "Source:" on the pie and the team labels, then update the screenshot (it is older than your final workbook). |
| 3 | POC + LangSmith monitoring | 25 | **23** | The workflow matches use case 1, and a person approves every draft (nothing is sent). Versioned prompt, held-out test set, code checks, time and cost per draft. Limits written honestly. | Your tests use invented emails only, and only 20 in the final test. You also did the timing test yourself. In Round 2, let 2–3 other people play customer service agents (classmates are fine) and time how long they take with and without the AI draft. |
| 4 | Cost / timeline + documentation | 15 | **14** | Every assumption has a label and a source. Main case, careful case, and a table showing when AI would *not* pay off. | The repo is large, which makes the core harder to find. Add a "Start here" line in the README. |
| 5 | Submission + decision write-up | 15 | **8 + pending** | Repo complete, on time, clear structure. | Write `feedback/round1_decision.md`: what you keep for Round 2, what you change, and why. Changing the use case is allowed and does not cost points. |
| | **Total** | **100** | **84 + up to 7** | | |

**In short:** A complete, honest and well-labelled project, with a real human check built in. The most important next step is to make the dashboard match your data (M4) and show your trust evidence (M7).

**Some ideas from looking at your project (your choice):**
- **Priority looks like the hardest part, and maybe not only for the AI.** Priority match is 70%, and your own human and intended labels agree on only 14 of 20. That suggests "priority" itself is not clearly defined yet. Two or three example emails per priority level in the prompt, or a simpler "urgent: yes / no", might help more than more prompt tuning.
- **Look closely at Product Support.** Queue match there is 0.4 (n=5), while the other queues are near 1.0. Reading those few misrouted emails could show whether the queue definition overlaps with Customer Service.
- **Use the human edits as a learning loop.** Every "Edited" or "Rejected" draft with a reviewer note tells you what the AI got wrong. Collecting them and looking at them every week is a simple, very convincing way to show Chleo how the system gets better, and it fits your versioned prompts.
- **Test the hard emails too.** Your test set is clean: one topic per email. Real inboxes have angry customers, two problems in one email, mixed German and English, or "see attachment". A few of those would show where the limits are.
- **One real example can beat seven charts.** For a CEO who fears a black box, showing one email → the AI draft → what the person changed may build more trust than any number. Your staff survey also says "need training" is the top reason against using it, so a one-page "how to review an AI draft" guide for the team could answer that directly.

Well done!
