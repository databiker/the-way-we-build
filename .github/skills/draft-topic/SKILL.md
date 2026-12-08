---
name: draft-topic
description: Plan, reorganize or develop a topic or the whole collection; use draft-guide for individual illustrated concepts.
---

# Draft a topic

Use this skill for editorial planning, reorganizing or integrated manuscript changes. A scoped parent issue to produce existing indexed guides routes to [run-guide-batch](../run-guide-batch/SKILL.md), not the single-PR development loop below.

1. Start at the [book index](../../../README.md#read-the-book). Inspect the target part, topic, existing guides and neighbors. Establish the reader's starting point, question and intended outcome from the [editorial standard](../../../docs/editorial-guide.md).
2. Decide which concepts belong together and in what order. Use [research-guide](../research-guide/SKILL.md) for uncertain foundations. Give consequential concepts separate guides; do not recreate intermediate sections.
3. Update the topic README using the [topic template](../../../docs/templates/topic.md). Number the guide links and folders consecutively in the same reading order. Preserve existing guide IDs, choose unused IDs for new concepts and update the part index when needed.
4. Apply the [alignment rule](../../copilot-instructions.md#maintain-alignment), run `python3 scripts/book.py --check` and inspect prerequisites and transitions. Report gaps beyond the assignment.

## Topic development loop

Keep a topic in one work order and PR. In a whole-book assignment, return its artifacts and review disposition to the outer loop.

1. **Develop.** Complete one guide at a time through [draft-guide](../draft-guide/SKILL.md), reusing sufficient evidence and applicable reviews.
2. **Integrate.** Read the assembled topic from the learner's starting point. Check prerequisites, transitions, examples, repetition and whether purposeful exercises support the intended outcome. Route material gaps to the owning guide or topic rather than lowering the outcome.
3. **Review and repeat.** Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) focused on progression and integration. Resolve material findings and return revisions for re-evaluation. Stop when scope is satisfied or report blockers with readiness unresolved.

## Whole-book planning loop

Use only for collection planning or cross-topic gaps.

1. **Ground.** Derive the audience, starting knowledge and observable destination from the editorial standard. Record material learner outcomes and unresolved assumptions there.
2. **Audit and reshape.** Follow the book index through the four parts and topic outcomes; inspect guide scope, actual content, practice and evidence where needed. Challenge coverage, depth, prerequisites, sequencing, repetition and the continuing example. Use research and topic planning to expand, split, combine or reorder material. Update canonical indexes and affected guides, not a parallel outline or coverage tracker.
3. **Review and repeat.** Obtain fresh-context review against the guiding intent, learner destination and proposed progression. Resolve material findings and repeat. Finish when no material in-scope planning findings remain, or report blockers.
4. **Test through drafting.** Select a representative topic or guide that tests a material planning assumption. If drafting is in scope, use the development loop; otherwise name the pending test. A reviewed plan is not evidence that guides or exercises are complete.

## Whole-book development loop

Use only when collection-wide development is assigned and the individual illustrated-guide experience has been accepted. Keep the work in one reviewable PR.

1. **Assess.** Inspect the indexed guides, evidence and applicable reviews against the intended learner destination. Route coverage or sequencing gaps through the planning loop.
2. **Develop in order.** Use the topic development loop to complete and review each required topic before moving on. Complete one guide at a time, resolving prerequisites at their source. Reuse sufficient work and stay within scope.
3. **Integrate and review.** Read the assembled collection as the learner. Obtain fresh-context review of the whole, reusing applicable topic reviews; check cross-topic progression, terminology, examples, prerequisites and practical outcomes. Route material findings back through topic development or planning and return affected work for re-evaluation.
4. **Finish or report blockers.** Finish when required guides and topics meet the completion standard and no material in-scope findings remain. Distinguish reviewed guides, executed exercises and publication readiness. If blocked, continue independent in-scope work and report limitations.

Checkpoint coherent changes in Git. Before a context handoff, record the candidate commit, review versions and dispositions, unresolved findings and next action in the existing PR or work-order handoff. Resume from that record and canonical files without restarting completed work or inventing new work orders.

Hand off through the [contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md), including review disposition and process improvement.
