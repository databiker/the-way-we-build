---
name: draft-topic
description: Plan, reorganize or develop a topic of The Way We Build; use draft-guide for individual illustrated concepts.
---

# Draft a topic

1. Start at the [book index](../../../README.md#read-the-book). Inspect the target part and topic, existing guides and neighboring topics. Establish the reader's starting point, question and intended outcome using the [editorial guide](../../../docs/editorial-guide.md).
2. Decide which concepts belong together and in which order. Use the [research skill](../research-guide/SKILL.md) for uncertain foundations. Give consequential concepts separate guides; do not create intermediate sections.
3. Update the topic README using the [topic template](../../../docs/templates/topic.md). Link directly to each canonical guide file in reading order. Move existing guides and preserve stable IDs; choose unused IDs for new concepts. Update the part index for new topics.
4. Apply the [alignment rule](../../../README.md#maintain-alignment), run `python3 scripts/book.py --check`, and inspect prerequisites and transitions. Report gaps rather than silently expanding scope.

## Topic development loop

Keep a topic in one work order and PR. In a [whole-book assignment](../../../README.md#book-manuscript-loop), return the topic artifacts and review disposition to the outer loop.

1. **Assess and develop.** Complete one guide at a time through the [guide loop](../draft-guide/SKILL.md), reusing sufficient evidence and applicable reviews.
2. **Integrate.** Read the assembled topic from the learner's starting point. Check prerequisites, transitions, examples, repetition and whether purposeful exercises support the outcome. Route gaps to the owning guide or topic; do not weaken the intended outcome.
3. **Review and repeat.** Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) of the assembled topic, focused on progression and integration. Resolve material findings and return revisions for re-evaluation. Stop when scope is satisfied or report blockers with readiness unresolved.

Hand off through the [contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md), including review disposition and remaining limitations.
