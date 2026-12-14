# Application responses

This reader saw only the [revised illustrated lesson](../illustrated-lesson/). The two prompts followed the unaided response in sequence, without feedback. The responses below are verbatim.

## Prompt 2

# Incident note — P52 strobe question

Both runs sent only “P52 permits photography.” That leaves out the restriction immediately below it. For a strobe used as a flash, the answer under edition 6 is no. I’m using the question’s association between “strobe” and “flash.” The guide excerpt doesn’t define “strobe,” so I’d keep that qualification in the answer.

## Reproduce the result

Ask “Can I use a strobe at P52?” with the same conversation, tools and instructions for each run. Confirm the cards actually belong to edition 6 and are available to the same user. The old guide explicitly permits flash, so verify the edition on the records even though both configurations specify the current guide.

In the lab, the word lookup finds the literal identifier P52 in A and C. B has no P52. The meaning lookup compares numerical representations of the query and passages. It can find the flash restriction even though B doesn’t contain the word “strobe.” The supplied rankings give these scores.

| Card | P52 by word | Strobe by meaning | Total |
| --- | ---: | ---: | ---: |
| A · Photography allowed | 2 | 1 | 3 |
| B · Flash forbidden | 0 | 2 | 2 |
| C · Closing time | 1 | 0 | 1 |

A and B reach the final sorter. C drops out. The live log confirms the same two inputs, but it starts too late to establish how they got there.

## Where the runs diverge

| Run | Sorter output | Space for evidence | Single change |
| --- | --- | --- | --- |
| Lab | A, B | 6 − (2 + 2 + 1) = 1 unit | Raise the total request limit from 6 to 7 units, leaving 2 for evidence. |
| Live | A | 6 − (2 + 1 + 1) = 2 units | Raise the final sorter’s return limit from 1 to 2 cards. |

In the lab, A takes the last unit. Returning more cards won’t fit B into the request. Live, one unit goes unused because the sorter returns only A. More space won’t bring B back.

Only A’s wording appears in either outgoing evidence block. Neither the card location nor the 1 May effective date appears there. The logs don’t establish how the app handled those fields internally. The arithmetic covers the two lines only. If the visitor asks about an earlier date, we’ll need to check the applicable edition and include the date information.

## Verify the repair

Replay each run with just its stated change. Inspect the sorter output for A and B, then inspect the actual outgoing evidence for “P52 permits photography. Flash is forbidden.” Check the answer separately. It should distinguish photography in general from using a flash. If both lines arrive and the answer still permits a flash, the evidence repair alone hasn’t solved the incident.

## Editor’s proposals

One passage for the entire guide would keep the lines together, but even A, B and C together cost three units, more than either repaired run has available. I’d keep the line locations and use A’s location to fetch its neighbor B from the same edition when needed.

A word lookup for “flash” can locate B in edition 6 if someone supplies that term. The visitor supplied “strobe.” B alone also gives no gallery identifier, and the old edition matches “flash” too. I’d use that lookup to check the index and keep the P52 lookup and edition check for answering visitors.

## Basis

I used “One title, two passages” for the version and location checks, “What if you call them dummy logins?” for literal and meaning matches, and “Which passages get through?” for combining rankings and checking the sorter’s input. “What does the app actually send?” covers omitted fields and space. “Try one change,” “Check your prediction” and “Where to look next time” explain how to isolate a limit and verify the request and answer separately. The scores and costs come from this incident. I used no outside sources.

## Prompt 3

I’d withdraw my recommendation to raise the live sorter’s limit. Its input was A (photography) and C (closing time). Returning both would fill the two available units with those two lines and still leave out “Flash is forbidden.” A better sorter could favor A over C, which the live sorter already did. It can’t choose B from that pair. The lab diagnosis is unchanged.

The earliest live record already lacks B. That puts the first problem at or before the handoff to the sorter. We can’t say B was ever found live. A and C happen to match the lab’s word results, but that doesn’t prove the live system skipped the meaning lookup. We also don’t know how it would rank B if given the chance.

I’d check the same live call in this order.

1. Verify the edition and location on A. Check that the service could read edition 6 and the visitor was allowed to see B. Confirm the extracted page contains B and that the index has a searchable card for it just below A.
2. Check the actual queries and filters. Did both lookups run? Get their lists before and after any limits. Look for B in the meaning results for “strobe.” Its absence from a literal P52 lookup would be expected.
3. Recompute the combined scores from those live lists and compare the selected pair with the logged A and C. If the lists and scoring match the lab, A earns 3, B earns 2 and C earns 1. In that case I’d inspect the step that passed C along instead of B. Without the earlier records, the cause stays open.
4. Once B reaches the sorter, check its output again. A limit of one still prevents both lines from passing through that route. A better sorter could now put B first and supply the decisive sentence for this question. To send both through the sorter, let it return two. The live request already has room.

For an immediate recovery, open the returned A card and use its stored location to fetch the very next line from the same authorized edition. The outgoing sentence alone lacks that location. Check that the neighboring line is B, then include A and B in the two available units. Verify the outgoing request and check that the answer permits photography while ruling out flash. Test the normal search path separately so the neighbor lookup doesn’t mask a continuing search problem.

I used “One title, two passages” for the edition, access and adjacent-line checks, “What if you call them dummy logins?” and “Which passages get through?” for the lookups and the limits of sorting, and “What does the app actually send?” and “Where to look next time” for the distinction between a returned card, the outgoing evidence and the answer. The scores and capacity come from the gallery question. I used no outside knowledge.
