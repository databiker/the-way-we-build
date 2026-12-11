# How does a second workflow pick up where the first stopped?

![A worker saves a backlog bookmark and measurements. The next worker reads them and checks GitHub. Below, issue 295 leads to its branch, committed illustration and existing PR 309.](guide-314.png)

Suppose a worker opens a pull request just before its run ends. The next worker finds a note saying “open the PR.” Following that note could produce the same output twice. The note tells the worker where to look. The pull request tells it what actually happened.

## What crosses the gap between two runs?

GitHub Next’s Perf Improver keeps a **backlog cursor**, a bookmark recording where it stopped. Its workflow enables `repo-memory` and asks each scheduled run to read memory at the start and update it at the end. Alongside the bookmark it records benchmark commands that worked, measurements already collected and links to submitted PRs. Repo memory stores files on a dedicated Git branch. With the default configuration that branch is `memory/default`. The next run gets those files even though the previous runner has exited. [Perf Improver workflow at the inspected revision](https://github.com/githubnext/agentics/blob/139fa09ef17cde4135e696ff8e7af09bc5ddfa6e/workflows/perf-improver.md) · [Repo memory reference](https://github.github.com/gh-aw/reference/repo-memory/)

A saved measurement can spare a second worker the cost of rediscovering a baseline. A saved PR number lets it check whether someone has since merged, closed or updated the change. That second step matters if the first worker opened the PR but stopped before recording its number. Perf Improver explicitly checks existing performance PRs before starting an optimization. Its published implementation rotates among tasks across runs. The factory article describes the earlier research, setup and implementation phases. [Workflow implementation](https://github.com/githubnext/agentics/blob/139fa09ef17cde4135e696ff8e7af09bc5ddfa6e/workflows/perf-improver.md) · [Peli’s multi-phase improvers](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows-multi-phase/)

## How a fresh guide worker reads GitHub

The book’s producer can reconstruct a handoff from ordinary GitHub records. Issue **#295** identifies the requested restart guide. The remote branch **production/issue-295** records the claim. Commit **9a28125** holds the guide and the illustrated PNG. **PR #309** connects that work to the issue. A worker that sees the PR already has its answer: skip this issue. The four objects are evidence of delivery to review. The record alone cannot establish that a prior run crashed or reveal what it had only drafted locally. [Issue #295](https://github.com/databiker/the-way-we-build/issues/295) · [Committed guide assets](https://github.com/databiker/the-way-we-build/tree/9a2812561c6e4678bdbc7e65b89f12333834b94d/guides/what-survives-a-vs-code-restart) · [PR #309](https://github.com/databiker/the-way-we-build/pull/309)

| What a later run finds | What it can safely conclude | What this producer does |
| --- | --- | --- |
| A matching open, draft or prior PR | Someone has already proposed work for this issue. | Inspect the PR and skip duplicate production. |
| A claim branch, with or without commits, and no matching PR | The issue was claimed. The branch alone says nothing about whether its owner is still working. | Leave an active worker alone. Preserve an incomplete claim for recovery and flag it once if possible. |
| An eligible issue with no claim, guide or prior PR | At inspection, the work appears available. Another worker could still claim it first. | Create the unique remote branch from current main before starting. If it already exists, yield. |

A local VS Code restart poses a narrower question. The same session may continue with its own worktree. Before repeating a file edit, inspect the destination for the expected change. A different worker can inspect remote commits and PRs, but cannot infer an uncommitted edit on someone else’s machine. In both cases, first find where the effect would be visible. [Restart guide and CSV exercise](https://github.com/databiker/the-way-we-build/pull/309) · [Companion work order on safe reruns](https://github.com/databiker/the-way-we-build/issues/138)
