# The Way We Build

This repository contains the illustrated guide collection and reading website (the product), together with the shared engineering workshop used to build and maintain them. Apply the README’s **Bird by bird** principle to the workshop itself. Start with the outcome the work order needs today and how you’ll verify it. Reuse what fits. Before adding a tool, rule or abstraction, ask what would fail without it. If the only reason is a possible future use, leave it out. Keep existing safeguards intact.

- Start at the [README](../README.md): find the existing part, topic and guide, then read only the relevant standards and skill. Use the [editorial](../docs/editorial-guide.md) and [visual](../docs/visual-guide.md) standards for acceptance; use skills for procedure.
- A request to develop an illustrated guide routes to [draft-guide](skills/draft-guide/SKILL.md), including actual artwork unless the assignment explicitly requests only a plan or brief. Do not treat developed prose or a composition brief as a finished illustration.
- A bounded batch or parent work order with an indexed part/topic `Scope` routes to [run-guide-batch](skills/run-guide-batch/SKILL.md), with fresh production/review agents, durable checkpoints and one PR per guide. Editorial coverage and sequencing changes instead route to [draft-topic](skills/draft-topic/SKILL.md).
- A request to critique a topic, part or collection routes to the [editorial outer loop](skills/draft-topic/SKILL.md#editorial-outer-loop). Challenge each guide's payoff and boundaries against its neighbors. A critique/proposal assignment produces a reviewable recommendation; implement restructuring only when that work is in scope.
- A request for one reusable storybook variation routes to the [kit procedure](../design/storybook/README.md#produce-one-reusable-variation). A parent listing asset issues routes to the [same batch controller](skills/run-guide-batch/SKILL.md#reusable-design-assets). The parent checklist sets the order.
- Keep the work scoped to the requested outcome. Use the [alignment rule](#maintain-alignment). For repository changes, use a working branch (`work-order-<issue>-<slug>` for issue-backed work), run applicable checks, and open a PR using the [template](pull_request_template.md). Link the issue; use `Closes #N` only when resolved. Do not commit directly to main or merge without explicit human approval. Read-only work needs neither a branch nor a PR.

## Maintain alignment

Preserve stable guide IDs (separate from reading positions) and source evidence. Keep numbered topic and guide paths aligned with their indexes; resolve historical work-order references with `python3 scripts/book.py --guide NN.NN`. Discover existing content before adding or moving files. Update directly affected links, scope, prerequisites and dependent artifacts; report out-of-scope follow-up rather than silently expanding work. Reset materially changed reviewed guides to the appropriate draft stage under the [completion standard](../docs/editorial-guide.md#guide-completion); invalidate affected review evidence. Use Git for history, not a second inventory.

Run `python3 scripts/book.py --check` after structural, navigation or guide-status changes. Run affected executable practice checks when moving files or modifying implementation. Report what actually ran; structural checks do not prove editorial or runtime correctness.

## Process improvement loop

At work-order handoff, separately assess the production process: identify observed missing guidance, unnecessary instruction, repeated work or human intervention; distinguish the work order, repository, tooling and execution causes. Record evidence and the smallest justified fix in the existing PR or work-order handoff, or record **No change needed**. Reuse existing artifacts; do not add instruction for every isolated failure or weaken acceptance checks.

For a process change, state the observable improvement expected from a fresh relevant work order. Keep it untested until that run; record whether it helped, added friction or needs revision. Retain, revise or remove guidance based on that evidence. Do not delay a ready deliverable for optional improvements.
