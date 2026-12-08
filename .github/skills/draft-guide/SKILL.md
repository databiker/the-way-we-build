---
name: draft-guide
description: Develop or revise one canonical illustrated concept guide, including research, actual artwork, review and handoff.
---

# Draft a guide

## Select the next guide

For an outcome-only assignment to develop the next guide, use `python3 scripts/book.py --next` (or follow the indexed reading order and statuses if the script is unavailable). Check open guide-specific work orders and PRs before committing to a candidate. Resume compatible in-flight guide work first, reusing its existing artifacts and PR; a broad topic or collection issue alone is not a guide claim. If existing work is blocked, report the blocker rather than duplicate it. Proceed to the first unclaimed unfinished guide only when the assignment permits independent work. Explicitly assigned guide work remains scoped to its target. If an older work-order link has moved, resolve the stable guide ID with `python3 scripts/book.py --guide NN.NN`. The script reads canonical files; it does not reserve work or query GitHub. Record the selected guide ID and any existing issue/PR in the current handoff before generating artwork.

## Develop the selected guide

1. **Understand.** Locate the guide by ID or through the [book index](../../../README.md#read-the-book). Open its folder. Read the topic scope, neighboring concepts and local `research.md`. Determine whether the outcome is a plan, a draft or an illustrated guide.
2. **Ground.** Use [research-guide](../research-guide/SKILL.md) for material evidence gaps. Reuse sufficient verified evidence.
3. **Turn the research into a use case.** In the existing illustration brief, use a verified finding to describe where the reader is working, what they have, and the question they need to answer. State the expected answer and what in the example establishes it. If the reader must recognize something on screen, specify what they should find and use the [product capture guidance](../../../docs/visual-guide.md#product-captures).
4. **Illustrate that decision.** Pass the use case and evidence to [design-illustration](../design-illustration/SKILL.md). Inspect the rendered picture at reading size. If the setting or the reason for the answer is missing, revise the picture here.
5. **Write from the picture.** With the rendered illustration in front of you, write the guide using the [editorial standard](../../../docs/editorial-guide.md) and [guide template](../../../docs/templates/guide.md). Connect a visible detail to the reader’s next decision. Use the research to explain important limits.
6. **Check and review.** Apply the [alignment rule](../../copilot-instructions.md#maintain-alignment), run `python3 scripts/book.py --check`, self-check against the [completion standard](../../../docs/editorial-guide.md#guide-completion), and set the appropriate draft status. Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) of the actual deliverable, resolve material findings and return revisions for re-review. Mark Reviewed only when the standard is met; if blocked, keep the draft status and report readiness as unresolved. Re-run structural checks after changing status.
7. **Hand off.** Record the candidate commit, artwork verification, review disposition, checks and limitations under the [contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md). For a guide inside a topic or collection work order, return results to the enclosing loop instead of opening a separate PR.
