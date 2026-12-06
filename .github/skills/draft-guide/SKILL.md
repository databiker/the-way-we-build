---
name: draft-guide
description: Develop or revise one canonical illustrated concept guide, including research, actual artwork, review and handoff.
---

# Draft a guide

1. **Understand.** Locate the guide by ID or through the [book index](../../../README.md#read-the-book). Read its topic scope, neighboring concepts and linked evidence. Determine whether the outcome is a plan, a draft or an illustrated guide.
2. **Ground.** Use [research-guide](../research-guide/SKILL.md) for material evidence gaps. Reuse sufficient verified evidence.
3. **Compose.** Develop one canonical guide in place using the [editorial standard](../../../docs/editorial-guide.md) and [guide template](../../../docs/templates/guide.md). Compose the visual explanation and supporting copy together through [design-illustration](../design-illustration/SKILL.md). For an illustrated-guide assignment, produce actual artwork, transfer and link it, and inspect the integrated result. Stop at a composition brief only when that is the requested outcome or production is blocked.
4. **Check and review.** Apply the [alignment rule](../../copilot-instructions.md#maintain-alignment), run `python3 scripts/book.py --check`, self-check against the [completion standard](../../../docs/editorial-guide.md#guide-completion), and set the appropriate draft status. Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) of the actual deliverable, resolve material findings and return revisions for re-review. Mark Reviewed only when the standard is met; if blocked, keep the draft status and report readiness as unresolved. Re-run structural checks after changing status.
5. **Hand off.** Record the candidate commit, artwork verification, review disposition, checks and limitations under the [contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md). For a guide inside a topic or collection work order, return results to the enclosing loop instead of opening a separate PR.
