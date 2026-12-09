# Token + context budget: combined-guide pilot

**8 December 2026 · follow-up to [#257](https://github.com/databiker/the-way-we-build/pull/257)**

## Publication candidate · 9 December 2026

[Read the revised guide](../../book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md). It keeps the original title and cat illustration. The question about how much to paste now opens the guide. The answer turns on one line in the report. Move the explanation of the detour to the appendix and the dates still tell you **when** deliveries were late. To explain **why**, you need that missing sentence.

The example also distinguishes the 700 free positions in the picture from a hypothetical 200-token output cap. With 50 reasoning tokens, that leaves at most 150 visible tokens. Adding the 100-token note still leaves 600 positions, so the same cap applies. This second comparison grew out of a reviewer’s example of an outage log and a repair note.

Both existing destinations stay available. Guide 01.14 carries the combined explanation. [Guide 01.23](../../book/01-the-worker/02-context-and-memory/06-what-is-a-context-budget/README.md) keeps the full allocation exercise and its original illustration. Neither ID moves. Any decision to retire that second page is separate.

The comparison below records the earlier pilot. Its six answers apply to the linked versions. The independent review of this revision is recorded on [PR #260](https://github.com/databiker/the-way-we-build/pull/260).

## Compare the actual guides

| Version | Read it | Teaching shape |
| --- | --- | --- |
| Original pair | [What is a token?](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md) + [What is a context budget?](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/02-context-and-memory/06-what-is-a-context-budget/README.md) | Two pages and illustrations: the cat/June report introduces tokens and capacity; a second July-churn example explains budgeting and sufficient evidence. |
| Combined candidate | [How much should I give it to read?](https://github.com/databiker/the-way-we-build/blob/748a367c8f087f2277d6298056edada34895244d/book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md) | One question, one retained picture, one June-delivery example. Tokens explain the counting unit; context capacity and budgeting explain the choice; an appendix variation challenges “send the shortest section.” |

Baseline: `dd8567ed220ac048cc761abcc38661ec256bc62d`. Tested illustrated draft: `748a367c8f087f2277d6298056edada34895244d`. Publication-review revisions clarify what a tokenizer is and explicitly name request formatting; the six-question responses below refer to the initial draft at that exact commit. The current candidate is available through the PR comparison, and the clarified copy receives candidate-specific re-review. This pilot preserves ID 01.14 and its folder; it does not retire 01.23 or implement the wider proposed reading order.

## What the combination changes

The payoff is immediate: choose what to supply for an answer, rather than learn two terms and wait to connect them. The original token guide already does much of this work. The draft builds on that strength by naming the shared capacity and allocation plan, retaining the separate output/reasoning limits, and making evidence sufficiency explicit in the same familiar situation.

The original token illustration is the only embedded picture. Its heading still says “What is a token?” while the page asks a broader question; its central report comparison already explains that broader choice. Supporting prose supplies limits the picture does not draw. Do not infer that an unchanged image automatically accepts rewritten teaching copy.

The separate code-token example leaves the main explanation; the original research retains their exact evidence. The budget guide's second set of 10,000-token numbers, business rule/approval story, API parameter and VS Code-specific paragraph are not repeated. Full-request accounting, finite capacity, generation allowance, separate output limit, reasoning use and sufficient evidence remain in the candidate. The original 01.23 page stays available for comparison. Its approval example teaches source authority more explicitly than this candidate; [needed context](../../book/01-the-worker/02-context-and-memory/04-what-belongs-on-the-desk/README.md) and [retrieval](../../book/01-the-worker/02-context-and-memory/05-how-does-retrieval-work/README.md) continue to own that learning. Any later retirement of 01.23 must preserve those prerequisites.

## Preserved artwork

No image or source asset was edited, regenerated, recompressed or re-exported. Local original bytes were checked against the source tree, and the published candidate inherits the same files.

| Original asset | Bytes | Git blob |
| --- | ---: | --- |
| 01.14 token illustration | 1,767,679 | `647e52991e45729e1623633e7e0c9a3fc269541a` |
| 01.23 budget illustration | 2,678,958 | `8d097f3cc6e7e14312f9dcab4bb27cf44b4df07f` |

## Reading check: what was actually understood

Two separate fresh AI readers received different versions. `/root/baseline_reader` read only the original pair and their actual images. `/root/combined_reader` first read the original token picture unaided, then read only the combined draft. Neither received the author's brief, research, critique, other version, expected answers or private rubric before answering. The common questions and expected-coverage rubric were fixed before either response. Each was asked to cite the supplied teaching material and identify gaps rather than fill them from prior knowledge.

The unaided image reading was: **“What is a token, and why should I send only the text needed for my question?”** The reader pointed to the definition, proportional bars and takeaway. It also observed that the picture gives the five-token count without showing the split; the guide prose supplies the missing pieces.

| Identical question / case | Original-pair reader | Combined-guide reader |
| --- | --- | --- |
| What useful question can the material answer? | Select “relevant, sufficient evidence, count the whole input, and reserve generation space subject to a separate output limit.” | Choose material that “preserves the evidence needed for the question while leaving room for generation.” |
| Is a token a word, and is the cat split universal? | Three words/five tokens in this example; different models can split text differently. Cited 01.14's split and final paragraph. | Three words/five tokens; the example's tokenizer and division-dependent counts do not establish a universal split. Cited the first explanatory paragraph. |
| 1,000 capacity minus complete input of 900 or 300: what remains, and is it a promised answer length? | 100 or 700 available; neither is promised visible length. Cited 01.14's “up to” table and 01.23's reasoning/output distinction. | 100 or 700 available; neither is promised visible length. Cited the bars and “available room, not a promised 700-token answer.” |
| 700 context positions remain, but the app allows 200 generated tokens including 50 reasoning tokens. With no other overhead, maximum visible answer? | 150; the 200-token generation cap binds. Applied 01.23's stated accounting. | 150; the 200-token generation cap binds. Applied the candidate's separate-limit and reasoning explanation. |
| A dispatch log has the dates; only a separate supplier note explains the cause. Is the shorter log sufficient? | No. Include causal evidence and needed dates. Applied 01.23's sufficient-evidence and applicability rule. | No. Include the relevant supplier note and dates. Applied the candidate's appendix variation and evidence takeaway. |
| Pasted text 300 + instructions 100 + history 200 + request structure 50, within a 1,000-token window: full input, remaining generation space, and response if needed evidence will not fit? | Input 650, room 350; change the plan rather than omit necessary evidence. Cited the budget checklist. | Input 650, room 350; split the question or retrieve targeted material rather than omit necessary evidence. Cited full-input accounting and the final practical paragraph. |

Both readers supported all six answers from their supplied version plus the numerical assumptions stated in the questions. Neither tested version explicitly defined request-structure tokens; both readers identified that limitation and included the extra 50 because the question explicitly supplied it. The final draft now names app-added request formatting, but this check does not establish that a beginner can discover hidden application overhead unaided.

The baseline reader found the visual capacity tradeoff clear, but noted that 01.23 repeats its allocation figures in prose. The combined reader also found the bars clear, but called the repeated evidence/space advice at the opening and ending “mildly repetitive.” These are recorded editorial observations, not measured engagement or a numeric taste score.

## Original pilot disposition

The bounded coverage check supports continuing with this combination for author review: the important budget distinctions fit around the accepted token picture without introducing the second business scenario. It does **not** show that comprehension improved: both AI readers answered the same questions successfully. The reason to prefer the candidate at this stage is editorial coherence and reduced repeated explanation, not a demonstrated learning gain.

Independent publication review found no material technical or visual blocker for this bounded comparison, while noting that the original budget folios make full-input accounting visible and the candidate supplies it in prose. The draft stays at Illustrated draft: comparison readiness is not whole-guide publication acceptance. The review prompted the terminology/accounting clarifications above. Exact candidate-specific re-review and structural/site validation are recorded in [PR #260](https://github.com/databiker/the-way-we-build/pull/260). The final human decision is whether the single question reads better and retains enough depth. If that judgment or a novice trial finds the combined explanation crowded, retain separate guides or revise the boundary; a lower guide count is not acceptance evidence.

## Limits of the original comparison

This was one AI reader per version, not a human learner study. Citation requirements cannot eliminate a model's prior knowledge. No API call, live token-allocation experiment or measured model-quality improvement was performed. The numbers are illustrative capacity arithmetic. The reader responses are coverage evidence, not proof of audience engagement.

If this candidate is accepted, choose its final location in the Worker sequence and decide how 01.23 remains resolvable before removing its standalone page. Update canonical indexes, navigation, affected links and dependent materials together. Preserve both original artworks and source research. This PR asks for comparison of one pilot, not approval to execute all 22 proposed destinations.

The first site run failed because an existing renderer test required the live token guide to contain a Markdown table. The pilot explains the bars in prose, so that content assumption no longer holds. The test now uses a small fixed Markdown table through the same guide-rendering path and retains its table/scroll-container/content assertions. No renderer or publication-status rule changed. Final workflow results are recorded in the PR.

Process result: the outer loop produced an actual candidate, a same-question baseline comparison and explicit preservation checks. It exposed a shared request-overhead teaching limit and mild remaining repetition. No additional process rule is justified by this single run; use the author's decision and any later novice evidence to retain or revise this boundary.
