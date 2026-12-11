# How do we know the factory is getting better?

![Three illustrated guide PRs arrive at a review desk. Each contains a PNG, but the automated reviewer reports it cannot see the artwork. The proposed experiment gives the reviewer the committed image.](guide-315.png)

Three guide requests each produced an illustrated pull request. All three also received prompt automated feedback. Yet each review identified the same blind spot: its author could read the text but had no image input. Faster feedback on the same three PRs would still leave the pictures waiting for inspection.

## Count one cohort from request to review

Take three consecutive guide issues, #293–295, and follow their linked production PRs from the first opening on December 10, 2026, at 5:50 p.m. Pacific through noon Pacific on December 11. Each issue counts once. Other guides and runs are outside this sample.

| Guide request | Linked PR | Opened Dec 10, Pacific | Age at noon Dec 11 |
| --- | --- | --- | ---: |
| [#293](https://github.com/databiker/the-way-we-build/issues/293) | [#306](https://github.com/databiker/the-way-we-build/pull/306) | 5:50 p.m. | 18 h 10 min |
| [#294](https://github.com/databiker/the-way-we-build/issues/294) | [#307](https://github.com/databiker/the-way-we-build/pull/307) | 6:36 p.m. | 17 h 23 min |
| [#295](https://github.com/databiker/the-way-we-build/issues/295) | [#309](https://github.com/databiker/the-way-we-build/pull/309) | 7:36 p.m. | 16 h 24 min |

**Delivery:** 3 of 3 issues had a PR containing a guide and illustration. **Integration:** 0 of 3 PRs had merged by the cutoff. All three were still open. Their median open age was **17 h 23 min**, calculated from exact creation timestamps and rounded to the nearest minute. That measures elapsed time with work outstanding. It includes unattended time and tells us neither reviewer labor nor the reason each PR stayed open.

**Review coverage:** the automated reviewer commented on all three within three minutes of opening. It reported inspecting the central PNG on **0 of 3**. The producers’ own inspections are separate evidence. An open PR may still be accepted later, and a merged guide still needs reader evidence before we can say it helped someone. These public PR records expose neither generation spend nor reader comprehension. [Review on #306](https://github.com/databiker/the-way-we-build/pull/306) · [Review on #307](https://github.com/databiker/the-way-we-build/pull/307) · [Review on #309](https://github.com/databiker/the-way-we-build/pull/309#pullrequestreview-6292487567)

## Change one part of the handoff

For the next three comparable guide PRs, give an image-capable reviewer the **committed publication PNG**. Ask it to inspect the page at reading size and explain one relationship it can trace, or identify where the relationship breaks. Record the commit, whether the image opened, the observation, and the time of that review. An unavailable image counts in the denominator as a missed inspection. A failed inspection that catches illegible text counts as coverage.

Compare documented visual inspections per three PRs with the **0/3** baseline. Also compare time from opening to the first usable visual review, recording any PR still waiting at the same follow-up age. Check whether maintainers agree with the observations before widening the trial. This tests one proposed change. The three existing PRs provide a baseline, not evidence of improvement over time.

GitHub Next’s **Central Agentic Ops** research prototype explores this question across repositories by bringing together workflow activity, costs and available outcomes. A local guide team can start smaller: count the requested deliverables, observe whether the reviewer could inspect them, and measure how long an unresolved handoff stays open. Cost per accepted guide would additionally need attributable run costs and an agreed acceptance event. [Central Agentic Ops](https://githubnext.com/projects/central-agentic-ops/)
