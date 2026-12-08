---
name: run-guide-batch
description: Run a bounded queue of illustrated-guide work orders or an indexed topic/part parent work order inside ChatGPT Work, with fresh production and independent review agents and one PR per guide.
---

# Run a guide batch

Use ChatGPT Work as the controller. Reuse [draft-guide](../draft-guide/SKILL.md) for production and [review-publication](../review-publication/SKILL.md) for acceptance. Keep each issue's deliverable in its own PR; this is a queue of work orders, distinct from the single-PR topic/collection development loop. Do not merge without human authorization.

## Reusable design assets

“Execute #218” runs its listed asset issues in order. For an asset parent, use its child checklist as the bounded queue and the [storybook kit procedure](../../../design/storybook/README.md#produce-one-reusable-variation) as the producer's instructions. Each child names one variation and its intended use. Check the kit inventory, issue claims and existing PRs before dispatch.

Apply the same claim, fresh producer, separate image-capable reviewer, repair limit, one-PR-per-issue and resume rules below. For the unaided reading, ask what expression or placement the reviewer sees in the preview. Then compare the exact source and preview to the original references and the child's acceptance criteria. Record the reviewed commit, original asset hash, independent verdict and checks in the child PR. A pose needs a reusable transparent image and an in-context preview. A placement needs editable settings and a preview assembled with the existing art.

Advance when the child PR has passed review or the child has a recorded blocker independent of the next item. Keep the parent checkpoint current. Human approval and the accepted variations appearing in the kit on main complete an asset batch. Book indexes, guide research and Pages publication apply to guide deliverables.

## Parent work orders

A guide issue defines one deliverable. A parent issue defines the outcome for an indexed topic or part, with a single scope line, for example:

```text
**Scope:** `book/01-the-worker/02-context-and-memory/README.md`
```

Use the same controller at both parent levels. A parent may link existing child issues (topic or guide); links are coordination references, not another book inventory or a second source of guide status. A scope is a canonical repository-relative part/topic README path, not a title search, branch or arbitrary directory. A request to execute the parent issue is sufficient authorization to produce its guides, not to merge PRs. A request to redesign coverage, sequencing or the book outline instead routes to [draft-topic](../draft-topic/SKILL.md).

1. Read the parent issue and current main; run the book check, then `python3 scripts/book.py --scope <indexed README path>`. The ordered JSON includes every indexed guide, including Reviewed, by stable ID, path and status. A part resolves its topics in book order. Reject unknown or ambiguous scope; never infer it from issue numbering.
2. Map each unfinished stable guide ID to exactly one existing guide issue (consult the parent references, search issues and inspect actual issue bodies/claims and PRs). Historical issue titles/paths may differ; verify the stable ID against the canonical guide. If a guide is already Reviewed on main, record it as complete and reconcile any stale issue separately; do not reproduce it. Resume a compatible active PR or checkpoint. For missing, ambiguous, closed-but-unfinished or conflicting work, record the blocker and do not create duplicates or silently reopen issues. If a nested topic parent is already active, reconcile its checkpoint and claims before dispatch. Never dispatch the same guide from competing parents.
3. Freeze the ordered scope and child mapping in a checkpoint comment on the parent issue. The batch is bounded by this resolved scope; process one guide at a time using the existing dispatch rules. Continue independent items if a blocker does not affect their prerequisites. On resume, compare the saved scope with current main, retain completed work and report membership or order changes rather than silently expand or shrink the assignment.

## Plan and checkpoint

1. For a count-based batch, resolve the requested starting issue and count; for a parent use the resolved scope above. Follow indexed reading order, not numerical issue or stable-ID order. Use `scripts/book.py --list` and `--guide NN.NN`; query current issues, open PRs and issue comments before claiming work. Resume compatible existing guide work rather than duplicate it. Respect explicit starting points; report skipped work and reasons.
2. Fix the bounded queue before production. Default to one guide in production at a time. Check prerequisites; use a prior accepted guide's unmerged snapshot as read-only context when necessary, keeping sibling PRs based on main. Do not silently merge or stack branches to supply context.
3. Put the batch checkpoint in the parent issue (for scoped work), existing batch work order or controller PR. Record the requested scope or count/start, ordered issue/guide/path mapping, main SHA, controller revision, current item and phase, agent identity, branch/PR, candidate commit/tree, original artwork hash, reviewer disposition, checks, blocker and next action. Link guide PRs for detailed evidence; do not create a second guide inventory in Git.
4. Before dispatch, re-read the issue and current PR/claim state. Record a claim comment on the issue, with the batch link, branch and controller session. GitHub comments are coordination evidence, not an atomic lock: if another active owner appears, reconcile before writing. Reuse the claim on resume; a stale claim requires checking its PR and recorded next action.

## Dispatch and accept each guide

1. Create an isolated worktree/checkout on `work-order-<issue>-<slug>` from the recorded main revision. Start a **new production agent with no inherited conversation** (`fork_turns="none"`). Supply only the work order, scope, checkout/base, controller revision, applicable repository procedures and any required read-only prerequisite snapshot. Do not supply a proposed teaching answer. Have the agent run draft-guide through a self-checked Illustrated draft, preserving the original image bytes and opening or updating that guide's draft PR. Return exact commit/tree, artwork checkpoint, checks and any blockers. The production agent must not accept its own deliverable.
2. Start a **different new image-capable review agent with no inherited conversation**. Follow review-publication's two-step handoff: first provide only the neutral candidate image and the unaided-reading question; record its response before revealing the work order, guide, research or brief. Then provide the generated exact-revision review packet, repository, assigned outcome and original oracle images. Withhold author rationale, intended answer and self-review verdict. Obtain candidate-specific visual, technical and editorial findings.
3. Route material findings back to the production agent on its existing branch/PR. Send the revised exact snapshot to the independent reviewer. Re-review affected content before accepting it. Checkpoint each iteration; after two unsuccessful repair/review cycles, preserve the draft and report the named blocker rather than loop indefinitely. Continue other queue items only when independent of that blocker.
4. After acceptance, record the maintainer-posted [acceptance receipt](../../../docs/guide-acceptance.md) in the existing guide PR, have the producer change status to Reviewed and rerun structure validation. Run the acceptance check against the final published PR head; a missing/stale receipt or later REVISE/BLOCKED disposition prevents readiness. A status-only follow-up can refer to the accepted content commit; any content change needs review again. Verify the committed artwork hash, final PR head, passing checks and ready-for-review state. Mark the batch item ready only after these checks; an open PR by itself is not completion.
5. Update the batch checkpoint and issue claim with the PR, phase, candidate and next action. Then dispatch the next queue item automatically, without another user prompt. Keep the controller out of guide authorship and keep producers out of each other's worktrees.

## Resume and finish

For a parent, report separately: already Reviewed on main, ready PRs, active or blocked guides, and not started. When every scoped guide is either Reviewed on main or independently accepted in a ready PR, obtain fresh-context integration review of the assembled topic(s) using the exact accepted snapshots in reading order. Check progression, prerequisites, terminology, repetition and the assigned outcome. Route material findings through the owning guide's existing revision and acceptance loop; do not bypass a review or merge a sibling to simplify review. A parent is ready for human batch approval only when its full scope and integration review pass. Keep the issue open until the approved guides are Reviewed on main, the expected scope still matches, and a successful Pages deployment publishes the scoped guides; record the evidence and close the parent only then. Never equate an open PR, a Reviewed candidate on a branch, or an individual guide count with a published parent outcome.

On interruption, re-read the durable checkpoint, actual issue/PR state and branch heads. Verify existing commits and artwork before resuming the recorded phase. Preserve the receipt and exact pending command in the durable checkpoint; fetch the artifacts into a new checkout and rerun acceptance before declaring an interrupted acceptance phase ready. Follow the [interruption test](../../../docs/guide-acceptance.md#interruption-and-resume); scratch paths alone are not recovery evidence. Do not regenerate an image, recreate a PR or rerun an accepted guide just because an agent/session ended. If runtime or tool limits prevent continuing, save the exact next action and report the boundary; do not promise execution after the turn ends.

Report the count requested and ready, draft/blocked items, one guide/PR link per item, review/check evidence and any human intervention. Assess the controller separately: did it select the right queue, dispatch fresh agents, preserve independent review, advance without user prompts and leave enough evidence to resume? Record observed improvements or **No change needed** in the existing handoff. A live batch proves that route only; scheduling, unattended recovery and higher concurrency remain untested until exercised.

Example requests: “Execute #184” (the scoped parent issue) or “Run the next three work orders starting with #56.” Do not create a schedule unless requested.
