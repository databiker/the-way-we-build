---
name: draft-topic
description: Plan, reorganize or develop a topic or the whole collection; use draft-guide for individual illustrated concepts.
---

# Draft a topic

Use this skill for editorial planning, reorganizing or integrated manuscript changes. A scoped parent issue to produce existing indexed guides routes to [run-guide-batch](../run-guide-batch/SKILL.md), not the single-PR development loop below.

1. Start at the [book index](../../../README.md#read-the-book). Inspect the target part, topic, existing guides and neighbors. Establish the reader's starting point, question and intended outcome from the [editorial standard](../../../docs/editorial-guide.md).
2. Decide which concepts belong together and in what order. Use [research-guide](../research-guide/SKILL.md) for uncertain foundations. Group concepts around satisfying reader questions and payoffs. Give a mechanism a separate guide when it needs room to become clear; challenge thin standalone definitions and repetition through the [editorial outer loop](#editorial-outer-loop).
3. For a critique/proposal assignment, record the proposed changes for review without changing canonical reading order. When restructuring is in scope, update the topic README using the [topic template](../../../docs/templates/topic.md). Number the guide links and folders consecutively in the same reading order. Preserve existing guide IDs, choose unused IDs for new concepts and update the part index when needed.
4. Apply the [alignment rule](../../copilot-instructions.md#maintain-alignment), run `python3 scripts/book.py --check` and inspect prerequisites and transitions. Report gaps beyond the assignment.

## Topic development loop

Keep a topic in one work order and PR. In a whole-book assignment, return its artifacts and review disposition to the outer loop.

1. **Develop.** Complete one guide at a time through [draft-guide](../draft-guide/SKILL.md), reusing sufficient evidence and applicable reviews.
2. **Integrate.** Read the assembled topic from the learner's starting point. Check prerequisites, transitions, examples, repetition and whether purposeful exercises support the intended outcome. Route material gaps to the owning guide or topic rather than lowering the outcome.
3. **Review and repeat.** Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) focused on progression and integration. Resolve material findings and return revisions for re-evaluation. Stop when scope is satisfied or report blockers with readiness unresolved.

## Editorial outer loop

Use for a topic, part or collection critique, before a consequential restructuring, or when accumulated production reveals repetition or weak reader payoff. Start with the requested scope and neighboring context; read broadly across it before repairing individual pages. Use the [reader-payoff standard](../../../docs/editorial-guide.md#earn-the-readers-attention). A passing individual review does not establish that a guide earns its place in the collection.

1. **Freeze and read.** Record the exact source revision, scope and reader destination. Follow the canonical indexes and read the actual guides in order. Inspect relevant research, practice and actual illustrations when judging those aspects; identify anything not inspected. Distinguish outlines from developed material. Note where curiosity, comprehension or momentum weakens, with exact passages or visible details. Do not infer reader reactions from a reviewer opinion.
2. **Challenge each guide and its neighbors.** Ask why care, what clicks and what changes. Identify the guide's contribution beyond material already taught. Compare an intact guide with plausible combinations, splits, moves, reshaping or removal. Preserve useful depth and prerequisites; a lower guide count or shorter copy is not the goal. If several pages only pay off together, propose one coherent explanation. Identify distinctions that combination could obscure and where they would survive.
3. **Make the proposal concrete.** For every guide in scope, record its current payoff, source evidence, disposition and reason. Offer a proposed reading sequence with a useful question and destination for each combination. Account for absorbed material and dependencies; use stable source IDs. For a critique/proposal assignment, keep this in one dated review document linked from the existing PR/work order. It is a review snapshot, not a second canonical index, status ledger or backlog. Do not move/delete guides or regenerate accepted artwork merely to illustrate the proposal.
4. **Calibrate judgment.** Compare a few strong and weak examples using actual passages and, for visual judgments, actual images. State what makes an example work or fail and what should be preserved. Distinguish author-approved preferences from proposed reviewer judgments. Reuse those comparisons on later runs; update them with accepted decisions and evidence instead of accumulating vague style rules or numeric taste scores.
5. **Review and repair the proposal.** Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) of the exact candidate, against the original scope and source collection. Ask the reviewer to challenge the proposed boundaries, losses of depth, missing payoffs and unsupported preference claims. Resolve material planning findings; leave disagreements requiring author judgment explicit. Stop when each in-scope guide is accounted for, proposed changes protect necessary learning, and the remaining decisions and limitations are reviewable. If independent review is blocked, open the requested PR and record readiness as unresolved.
6. **Test and feed back.** Name the smallest drafting comparison or reader trial that could disprove the recommendation, including the original baseline, what must survive and what would count as a failure. Execute it only when drafting/testing is in scope; otherwise record it as pending. When restructuring is authorized, update canonical guides, indexes, links and dependent artifacts together under the alignment rule. Preserve source evidence and accepted assets; record an explicit old-ID/destination compatibility decision before retiring a guide. Materially rewritten guides require renewed acceptance. Use actual reader/review evidence to retain, revise or reject the change, then carry the useful judgment into the next production assignment. A persuasive critique is not evidence of improved learning.

For a bounded part review, use the same loop without expanding into unrelated parts. For a whole-book planning assignment, use it inside the audit-and-reshape step below. Example run: [The Worker critique](../../../docs/reviews/the-worker-editorial-critique.md).

## Whole-book planning loop

Use only for collection planning or cross-topic gaps.

1. **Ground.** Derive the audience, starting knowledge and observable destination from the editorial standard. Record material learner outcomes and unresolved assumptions there.
2. **Audit and reshape.** Follow the book index through the four parts and topic outcomes; inspect guide scope, actual content, practice and evidence where needed. Challenge coverage, depth, prerequisites, sequencing, repetition and example choices. Use the [editorial outer loop](#editorial-outer-loop) to challenge payoff and guide boundaries, then research and topic planning to expand, split, combine or reorder material. Keep a critique-only proposal in its review record; when implementing changes, update canonical indexes and affected guides, not a parallel outline or coverage tracker.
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
