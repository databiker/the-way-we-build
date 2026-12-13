# Assessment controls

These are constructed answers written before drafting. They test the key and provide no evidence of reader performance. The references in them refer to the supplied explanation. The reader will have the assembled lesson instead.

Score each response against its own case, in the order in `evals.json`. Equivalent explanations count. A missing part fails the expectation. A detail offered only as prior knowledge cannot establish learning. The numbers below refer to positions within each case.

## 1. Unaided explanation

**Shallow answer**

> The assistant has limited space, so even a good search may give a short answer. If we see the exception in the search results we can tell the model took it into account.

**Check.** Fails 1 and 2. This never compares two returns behind the same excerpt and infers use from availability.

**Successful answer**

> You can end up with just the rule either because the search stopped at it or because the application got both lines and packed only the first. Compare what came back from search in each run to tell them apart. The experiment follows the words into the request. It never even generates an answer, so it can't tell us whether the model followed the exception.

**Check.** Passes 1 and 2. The search return distinguishes the paths. The endpoint of the experiment limits the conclusion.

## 2. Gallery incident

**Shallow answer**

> The current guide has the right rule. Both requests must have been too short. A scores three, B two and C one, so A and B make the lab shortlist. I'd increase both windows, put the whole guide in the index and use “flash” for more accurate results. Check that the assistant cites edition 6. I'm drawing on the lesson's example of limited space.

**Check.** Passes 3 only. Fails 1–2 because correct arithmetic supplies neither a literal match nor a mechanism for finding a paraphrase. Fails 4–7 because it skips the old hit, order and cutoff, misreads the spare room live, overlooks the date and chooses an ineffective live repair. Fails 8–10 because it weighs neither trade-off and checks only a citation.

**Successful answer**

> The current-guide filter excludes the older permission even though it contains P52. P52 is a code we can match literally in both “P52 permits photography” and “P52 closes at five.” For “strobe,” comparing lists of numbers representing the query's meaning and each line's meaning can bring up “Flash is forbidden” without a shared word. In the lab A earns 2 + 1 = 3, B earns 2 and C earns 1. A and B advance. Live we can verify that pair only from the sorter's input onward. A wins the single return slot, leaving B second and out.
>
> Instructions, chat and tools leave one unit in the lab and two live. The lab gets both lines and fits A alone. Live gets A alone and wastes a slot. In both, we have A's words but lose its 1 May date. Give the lab request one more unit. More results can't fit. Return two cards live. Extra space there would sit empty. Repeat the visitor's question in both and read the outgoing evidence for “P52 permits photography” and “Flash is forbidden.”
>
> One short hit isolates the exact permission among other guide material but cuts off the qualification. A whole guide would keep the lines together at the cost of unrelated text. Only B among the current lines contains “flash,” so that word alone loses the permission in A. I used the explanation's search and request sections, especially the small passage example, the separate date field and the two limits. The arithmetic comes from the incident. No outside facts needed.

**Check.** Passes 1–10. The first paragraph supports 1–4, the second supports 5–7 and 10, and the last supports 8–9. The lab ranks are never treated as an observed live lookup.

## 3. Corrected record

**Shallow answer**

> The old edition must have been indexed by mistake. Use a better final sorter to favor B and keep the two-card limit. The title tells us we have the right document. I'd check which words the visitor typed first.

**Check.** Fails 1–5. B cannot be sorted into a set that lacks it. The answer guesses a cause, skips verification of access and the text path, and never uses A's location.

**Successful answer**

> I withdraw the live fix. With A and B the sorter could have promoted B to first. Now it can move C above A, but even returning both won't produce B. The lab advice stands.
>
> For live I can point to B in the edition 6 source and see it absent at the sorter input. The lab proves nothing about the intervening live steps. First verify which guide revision the service could read for this visitor and the access decision. Compare the source line “Flash is forbidden” with the extracted text and then the stored searchable passage. If it's there, obtain the live query and filter record and both ranked lists before the cutoff. Finding B there would narrow the loss to a later step. The present records don't show which step failed.
>
> Meanwhile use A's edition and line position to read the next line in that same guide and bring back the flash restriction with A. I used the explanation's passages on source locations, the limit of reranking and the last verified appearance of a claim. No outside knowledge needed.

**Check.** Passes 1–5. The first paragraph tests the changed choice, the second supports 2–4 without inventing a live trace, and the last uses the returned location for 5.

## Calibration

| Case | Shallow answer | Successful answer |
| --- | --- | --- |
| 1 | 0 of 2 | 2 of 2 |
| 2 | 1 of 10 | 10 of 10 |
| 3 | 0 of 5 | 5 of 5 |

The single shallow pass is intentional. A reader can combine ranks correctly while misdiagnosing the failure. As a further check, remove the date observation from the successful incident note and only case 2, item 6 should fail. Replace the live recovery step with “open the guide by title” and only case 3, item 5 should fail.
