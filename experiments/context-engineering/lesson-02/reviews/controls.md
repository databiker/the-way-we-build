# Reserved reader test for lesson 2

These are constructed answers for checking the key before production. Keep them separate from the reading session. Send only one prompt at a time, in order. Preserve the first reply before revealing the case. Give no feedback between replies.

The numbers below refer to the prompt and the position of the exact expectation in [evals.json](evals.json). Score each against its own reply. Accept equivalent language. A correct guess, a passage copied without application or a point supplied solely by outside knowledge earns no credit. The passage references in the examples refer to the planning explanation in §§3–4. Check the real reader's references against the finished lesson.

## Control A · A plausible misconception

1. “The assistant can miss an exception if it gets buried in the middle of a long document. Once search has found the right guide, the model can read it all. I'd move the important rule up and compare the new answer with the first one.”
2. “Entry 17 reached the model, so the timing is last visible there. I'd rank 17 first so the model pays attention. My replay would show ‘Standard orders take 2 days’ with a reference to entry 17. That should guarantee the right answer since the model has the reference. I'm relying on the discussion of position in §4 and assuming that a reference opens the whole entry.”
3. “The timing is still available at the search hit for entry 17. Start by boosting it. If it comes back first, that proves we've fixed it. Yes, putting it ahead of 12 should work because it points to the right entry. I'm using §3 on ranking and the same assumption about references.”

## Control B · A successful application

1. “Finding the guide might mean search returned a paragraph but left out the next paragraph with the exception. Or search could have returned both and the app only packed the first. I'd look for the exception itself in the returned passages and compare them with what actually went into that call. If it was already missing from the results, start earlier.”
2. “I last see the five days in result 17's note. The standard text made it into the request while that note disappeared. I'd have the part building the request include the note alongside the text. I'd look for ‘Standard orders take 2 days. Allow 5 days for foil.’ That would show both reached the model. We stop before its reply, so we still don't know whether it will apply them correctly. I used the separate date field in §3 and the limit of the demonstration in §4. No outside knowledge.”
3. “Only the guide's footnote still says it. I'd check whether turning entry 17 into searchable text kept that footnote. Seeing ‘Allow 5 days for foil’ attached to 17 in the returned records would be progress. Putting 17 first just swaps two records that both lack those words. I used §3 on the limits of a second ranking pass. No outside knowledge.”

## Applying the key

| Check | Control A | Control B |
| --- | --- | --- |
| 1.1 | Fail. Assumes a hit exposes the whole guide. | Pass. The next paragraph can be absent from search. |
| 1.2 | Fail. Attributes the loss to attention alone. | Pass. The app packs only the first of two returned paragraphs. |
| 1.3 | Fail. Compares answers, leaving the loss unlocated. | Pass. Checks the exception in the results and that call's input. |
| 2.1 | Fail. Equates the entry's text in the input with its missing note. | Pass. Identifies the note on result 17. |
| 2.2 | Fail. Changes ranking without accounting for the missing field. | Pass. The missing note beside surviving text motivates including that field in the request. |
| 2.3 | Fail. A reference leaves the foil timing unstated. | Pass. Both durations have the right scope in the proposed input. |
| 2.4 | Fail. Claims the reference guarantees correctness. | Pass. Recognizes that the trace ends before the reply. |
| 3.1 | Fail. Places the timing in a result with an empty note. | Pass. Locates the last copy in the guide footnote. |
| 3.2 | Fail. Starts with ranking. | Pass. Checks whether extraction preserved the footnote. |
| 3.3 | Fail. Rank alone supplies no evidence of recovered content. | Pass. Checks for the actual foil condition on the returned record. |
| 3.4 | Fail. Treats moving an empty record field as a way to recover it. | Pass. Explains why neither candidate can supply the timing. |

Control A passes 0 of 11 checks. Control B passes 11 of 11. As a narrower check, substitute “I’d look for 17 to come back first” for the recovery observation in B3. That loses only 3.3. The first investigation and the explanation of the sorter's limits remain separately assessable.

The changed record locates a gap but cannot identify the exact earlier operation that caused it. Accept any justified route to recovering the source text. An earlier check can pass even if a later check fails. These controls test discrimination on constructed replies. They supply no evidence of reader performance.
