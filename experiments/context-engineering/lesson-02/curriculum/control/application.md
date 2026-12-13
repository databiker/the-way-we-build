# Application responses

This reader saw only the [earlier illustrated lesson](https://github.com/databiker/the-way-we-build/tree/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/illustrated-lesson). The two prompts followed the unaided response in sequence, without feedback. The responses below are verbatim.

## Prompt 2

# Incident note — P52 strobe question

Replay “Can I use a strobe at P52?” against floor guide edition 6, effective 1 May. Confirm that A and B are adjacent at P52 and that the old permission to use flash is absent. Both requests contained only “P52 permits photography.” That leaves out the restriction that settles the question. Assuming the visitor means a strobe used as a flash, the answer should be no.

## Reproduce the ranking

The lab’s word lookup finds the literal label P52 in A and C. B has no P52 in its text. The meaning lookup connects “strobe” to “flash” in B even though the words differ. It ranks the general photography line A second. The question supplies those rankings. It doesn’t give the internal scoring that produced them.

| Card | Word points | Meaning points | Sum |
| --- | ---: | ---: | ---: |
| A — P52 permits photography. | 2 | 1 | 3 |
| B — Flash is forbidden. | 0 | 2 | 2 |
| C — P52 closes at five. | 1 | 0 | 1 |

A and B advance to the final sorter. In the lab it returns both in that order. Live, we can verify that A and B reached the sorter and only A came out. The live log starts too late to establish how the earlier lookups ranked or scored anything.

## Find the loss and change one limit

- **Lab.** The six-unit request spends five units on instructions, conversation and tools (2 + 2 + 1). A uses the last unit. B made it through search but couldn’t fit. Raise the request limit from six to seven units, keeping the other costs fixed. That leaves two units for the two lines.
- **Live.** The same six-unit limit leaves two units for evidence after the other costs (2 + 1 + 1). The sorter returns only A, leaving one unit unused. Raise its return limit from one to two. Giving the request more space would still leave the app with only A.

In both outgoing evidence strings, A’s text survives, including the label P52. There’s no separate card location or effective date in that text. We can’t tell whether the system used those fields earlier or supplied them elsewhere. The two runs also give us no evidence that the old edition caused this failure.

## Verify the repair

Repeat the same question with only the indicated limit changed in each run. Record the edition, card locations and dates, sorter input and output, and exact outgoing request. Check that the sorter returns A then B and that the evidence reads “P52 permits photography. Flash is forbidden.” Confirm that B belongs to P52 and the old permission is absent. Test the answer separately. If the model still permits the strobe, hold the rest of a test request fixed, change B to allow flash and compare the answers.

## Editor’s suggestions

Keeping the entire guide together would keep A and B together, but even the three known lines would exceed either original evidence allowance under the stated per-line costs. With the lesson’s whole-passage selection rule, the app could drop the entire guide. I’d try fetching the adjacent restriction with A and check that both lines fit.

A word lookup for “flash” alone could find B but would miss A’s P52 label and general permission. B by itself doesn’t identify the gallery in its text. The old permission also contains “flash,” so the edition check still matters. Neither proposal addresses the lab’s lack of space.

## Basis and uncertainty

I used “One title, two passages” for how adjacent lines get separated, “Try one change” for whole-passage selection, “Check your prediction” for isolating the limiting step and the risk of finding only the exception, and “Where to look next time” for the replay and model test. The lookup lists, points, version details and costs come from the incident question. I used the supplied meaning match to interpret “strobe” as flash. No outside sources were used.

## Prompt 3

The correction changes the live fix. I’d withdraw the recommendation to raise the sorter’s limit. It received A (“P52 permits photography.”) and C (“P52 closes at five.”). Returning both would fill the spare unit with closing time. A better sorter could put the more relevant of those two lines first, which the live sorter already did. No ordering of A and C can supply “Flash is forbidden.”

The live record establishes that B was already missing at the sorter’s input. It doesn’t establish why. A and C match the lab’s word results, but that coincidence doesn’t prove the live system used only word lookup. The lab’s combined scores would have sent A and B to the sorter. We need the earlier live records to explain the difference. The lab diagnosis is unchanged. Its two returned lines need seven total request units with the other costs held fixed.

**Recover the wording now.** Use the returned A card’s location to open the current guide at P52. Verify edition 6, effective 1 May, and fetch the line immediately below A. Add that line alongside A when building the request, after the one-result limit. Live has two units available, so both lines fit. The evidence should read “P52 permits photography. Flash is forbidden.” Assuming the strobe is being used as a flash, tell the visitor it’s prohibited. If only the outgoing text is available, retrieve the A card or locate that line in the current guide first. The evidence string itself lacks the separate location and date.

**Trace the live failure in order.**

1. Check the current guide against the actual searchable cards. Verify that B exists, is associated with P52 and is eligible under the live edition and date settings. Confirm the old permission is excluded.
2. Inspect the live question and the words actually sent to each lookup. Did both run? Capture their separate ranked lists and any limits or exclusions. B lacks the literal P52 label, so its absence from the word list alone would be unsurprising. Check whether the meaning lookup returned B for “strobe.”
3. If B appears, follow its points through the combined ranking and the cut to two cards. With the lab lists and rules, A scores 3, B scores 2 and C scores 1. Check where the live results diverged and what actually went into the sorter. If records are missing, repeat with these steps recorded and distinguish the replay from evidence of the original run.
4. Repair the first verified loss and replay the same question. Even if A and B now reach the sorter, a one-card limit still can’t pass both separately. Return both or keep the neighboring-line step. Check the exact outgoing request for both lines, then test the visitor’s answer separately.

**Basis.** “One title, two passages” explains why the source link can hide a missing line. “Try one change” and “Check your prediction” separate the number returned from the room available. “Where to look next time” suggests fetching the neighbor and checking the actual request. The detailed lookup and ranking checks are deductions from the gallery questions. I used their strobe-to-flash match and no outside sources.
