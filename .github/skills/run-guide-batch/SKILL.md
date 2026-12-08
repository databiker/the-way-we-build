---
name: run-guide-batch
description: Run a bounded queue of illustrated-guide work orders inside ChatGPT Work, using fresh production and independent review agents and one PR per guide. Use for a batch or a request to continue through several work orders without another prompt between guides.
---

# Run a guide batch

Use ChatGPT Work as the controller. Reuse [draft-guide](../draft-guide/SKILL.md) for production and [review-publication](../review-publication/SKILL.md) for acceptance. Keep each issue's deliverable in its own PR; this is a queue of work orders, distinct from the single-PR topic/collection development loop. Do not merge without human authorization.

## Plan and checkpoint

1. Resolve the requested starting issue and batch count. Follow indexed reading order from that guide, not numerical issue or stable-ID order. Use `scripts/book.py --list` and `--guide NN.NN`; query current issues, open PRs and issue comments before claiming work. Resume compatible existing guide work rather than duplicate it. Respect explicit starting points; report skipped work and reasons.
2. Fix the bounded queue before production. Default to one guide in production at a time. Check prerequisites; use a prior accepted guide's unmerged snapshot as read-only context when necessary, keeping sibling PRs based on main. Do not silently merge or stack branches to supply context.
3. Put the batch checkpoint in the existing batch work order or controller PR. Record the requested count/start, ordered issue/guide/path mapping, main SHA, controller revision, current item and phase, agent identity, branch/PR, candidate commit/tree, original artwork hash, reviewer disposition, checks, blocker and next action. Link guide PRs for detailed evidence; do not create a second guide inventory in Git.
4. Before dispatch, re-read the issue and current PR/claim state. Record a claim comment on the issue, with the batch link, branch and controller session. GitHub comments are coordination evidence, not an atomic lock: if another active owner appears, reconcile before writing. Reuse the claim on resume; a stale claim requires checking its PR and recorded next action.

## Dispatch and accept each guide

1. Create an isolated worktree/checkout on `work-order-<issue>-<slug>` from the recorded main revision. Start a **new production agent with no inherited conversation** (`fork_turns="none"`). Supply only the work order, scope, checkout/base, controller revision, applicable repository procedures and any required read-only prerequisite snapshot. Do not supply a proposed teaching answer. Have the agent run draft-guide through a self-checked Illustrated draft, preserving the original image bytes and opening or updating that guide's draft PR. Return exact commit/tree, artwork checkpoint, checks and any blockers. The production agent must not accept its own deliverable.
2. Start a **different new image-capable review agent with no inherited conversation**. Follow review-publication's two-step handoff: first provide only the neutral candidate image and the unaided-reading question; record its response before revealing the work order, guide, research or brief. Then provide the generated exact-revision review packet, repository, assigned outcome and original oracle images. Withhold author rationale, intended answer and self-review verdict. Obtain candidate-specific visual, technical and editorial findings.
3. Route material findings back to the production agent on its existing branch/PR. Send the revised exact snapshot to the independent reviewer. Re-review affected content before accepting it. Checkpoint each iteration; after two unsuccessful repair/review cycles, preserve the draft and report the named blocker rather than loop indefinitely. Continue other queue items only when independent of that blocker.
4. After acceptance, have the producer record the exact disposition in its PR, change status to Reviewed and rerun structure validation. A status-only follow-up can refer to the accepted content commit; any content change needs review again. Verify the committed artwork hash, final PR head, passing checks and ready-for-review state. Mark the batch item ready only after these checks; an open PR by itself is not completion.
5. Update the batch checkpoint and issue claim with the PR, phase, candidate and next action. Then dispatch the next queue item automatically, without another user prompt. Keep the controller out of guide authorship and keep producers out of each other's worktrees.

## Resume and finish

On interruption, re-read the durable checkpoint, actual issue/PR state and branch heads. Verify existing commits and artwork before resuming the recorded phase. Do not regenerate an image, recreate a PR or rerun an accepted guide just because an agent/session ended. If runtime or tool limits prevent continuing, save the exact next action and report the boundary; do not promise execution after the turn ends.

Report the count requested and ready, draft/blocked items, one guide/PR link per item, review/check evidence and any human intervention. Assess the controller separately: did it select the right queue, dispatch fresh agents, preserve independent review, advance without user prompts and leave enough evidence to resume? Record observed improvements or **No change needed** in the existing handoff. A live batch proves that route only; scheduling, unattended recovery and higher concurrency remain untested until exercised.

Example request: “Run the next three work orders starting with #56, using fresh production and review agents, and open one PR per guide.” Do not create a schedule unless requested.
