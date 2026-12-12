# Does a shorter README change what readers learn?

All six readers could explain the central mechanism on their first look. Keep the shorter instructions. The most consequential error appeared in the longer version of #312, where plausible job names would mislead anyone trying to inspect the real workflow.

These are first-pass experiments for [PR #349](https://github.com/databiker/the-way-we-build/pull/349). Each pair links to the full exports and the producers’ original research notes. The notes predate independent review. The illustrations are unpublished candidates.

| Question | 745 words | 318 words |
| --- | --- | --- |
| [How did one issue become an illustrated guide?](https://github.com/databiker/the-way-we-build/issues/310) | [C](310/main.png) · [Research](310/main.md) | [A](310/short.png) · [Research](310/short.md) |
| [What goes into one agentic workflow?](https://github.com/databiker/the-way-we-build/issues/312) | [F](312/main.png) · [Research](312/main.md) | [B](312/short.png) · [Research](312/short.md) |
| [How do retries repeat a job without repeating its effects?](https://github.com/databiker/the-way-we-build/issues/324) | [E](324/main.png) · [Research](324/main.md) | [D](324/short.png) · [Research](324/short.md) |

## What readers understood

Each AI reader saw only one anonymous export. The following summaries include the points they found confusing.

### #310 · From issue to pull request

| [C · Original](310/main.png) | [A · Short](310/short.png) |
| --- | --- |
| ![Original binder and highlighted row](310/main.png) | ![Short binder and ID 42](310/short.png) |

**C** traced the restart question into an open PR and identified the judgment involved in choosing a row to illustrate. The reader couldn’t identify the highlighted row.

**A** traced the same journey and distinguished the producer’s choice of example from the automated checks. The reader noticed that the exercise hadn’t run live, but wanted a clearer connection to the restart and an explicit comparison target for the PNG.

Keep A’s repeated ID 42 and separate checks. Borrow C’s explicit comparison of the original file with the commit. The miniatures are redrawings. [PR #309](https://github.com/databiker/the-way-we-build/pull/309) was open when checked.

### #312 · Who can write?

| [F · Original](312/main.png) | [B · Short](312/short.png) |
| --- | --- |
| ![Original workflow with incorrect job names](312/main.png) | ![Short workflow with selected actual jobs](312/short.png) |

**F** described the Markdown, compiler, read-only agent and separate writer. The reader questioned the aside about the guide producer and could not find the community label in the pictured instructions.

**B** also explained how a proposal becomes a checked write. The reader wanted to know what detection checks and where community appeared in the instructions.

Keep B. The [compiled workflow](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.lock.yml) includes agent, detection and safe_outputs. F invents a separate check-label job. Both producers independently caught the difference between the article and the scheduled scan in the pinned files. A revision should show the relevant [prose](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.md) alongside the allowed labels and explain threat detection.

### #324 · An interrupted write

| [E · Original](324/main.png) | [D · Short](324/short.png) |
| --- | --- |
| ![Original retry and concurrency warning](324/main.png) | ![Short retry with the same key on the issue and ledger](324/short.png) |

**E** explained the interrupted write, the stable key and the need for enforcement when workers overlap. The reader questioned why the queue already showed the issue number.

**D** explained how to find the existing issue with B7 and distinguished a dispatch preview from a retry. Both readers wanted a reason to use replay in this example.

Keep D’s B7 ledger and add E’s concurrency warning. Both mastheads misspell The Way We Build. Correct them before publication. The two producers tested sequential retries with local SQLite simulations. Neither ran a live GitHub worker.

## Method and limits

[Original](https://github.com/databiker/the-way-we-build/blob/686a8e697c65d499ea240d5d7138d291713831da/README.md) and [short](https://github.com/databiker/the-way-we-build/blob/93f727ec2f0231eb486aa3aeb290a23c6cc5b084/README.md) differed only in the root README. Six independent sessions used the same model, issue within each pair, visual instructions, workshop scene and Anatomy of an Agent reference. Producers researched separately. All six exports passed the 1122 × 1402 canvas check.

Random letter assignments hid the branches from readers. Each received the same takeaway question plus a request to identify confusing details. A separate blind AI editor preferred A, B and D for the repeated row ID, the visible handoff from read to write and the consistent queue key. The source audit had access to the assignments. No reader missed the central question, so neither arm triggered a takeaway revision. There were zero redraws in either arm. The number needed for publication remains unmeasured.

One sample per condition and AI reviewers limit this result. The cases all had detailed issue descriptions. A one-line request might behave differently.
