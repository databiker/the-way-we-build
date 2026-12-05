---
name: draft-section
description: Create, develop or revise a canonical section of The Way We Build, including scene-led lesson outlines, manuscript prose, transitions and learner exercises. Use for one bounded section, not an entire chapter plan.
---

# Draft a section

1. **Understand the assignment.** Locate the section through the [book index](../../../README.md#read-the-book) and chapter overview. Read its brief, manuscript and existing research; consult neighboring or dependent material as needed to establish scope and prerequisites.
2. **Fill evidence gaps.** Use the [research procedure](../research-section/SKILL.md) for new claims, missing evidence or uncertain mechanisms. Reuse sufficient verified evidence.
3. **Draft in place.** Develop `manuscript.md` to the brief using the [editorial guide](../../../docs/editorial-guide.md) and [section template](../../../docs/templates/section.md), including their status and evidence conventions. Preserve lesson IDs, examples and acceptance criteria. Consult the guide's examples only when needed; flag scope conflicts rather than changing the brief to justify the draft.
4. **Validate alignment.** Apply the [alignment rule](../../../README.md#maintain-alignment) and run `python3 scripts/chapter_outline.py --check`.
5. **Review and revise.** Self-check with the [review procedure](../review-publication/SKILL.md), then complete its [fresh-context manuscript review and revision loop](../review-publication/SKILL.md#fresh-context-manuscript-review) within the same work order. Complete that process before opening a review-ready PR or declaring a revision ready; if blocked, report readiness as unresolved.
6. **Hand off.** Follow the [repository contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md). Record the reviewed version, disposition, checks and remaining limitations as required by the review procedure.
