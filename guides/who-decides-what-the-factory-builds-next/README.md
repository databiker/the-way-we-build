# Who decides what the factory builds next?

![Illustrated guide comparing GitHub Next’s issue triage with The Way We Build’s selection process. The roadmap leads past issue 310, already covered by PR 330, to a branch claiming issue 311.](guide-311.png)

A maintainer has one production slot and two good ideas. One arrived yesterday. The other explains a decision readers need to understand before the later chapters. Which gets the slot? In this repository the maintainer chooses the reading sequence, and the producer checks which chapter in that sequence is ready to build. The numbered **Build order** is where a maintainer can change that decision. [Editorial roadmap #317](https://github.com/databiker/the-way-we-build/issues/317)

## What happens when an issue arrives?

GitHub Next’s published issue-triage workflow starts when an issue opens or reopens. It reads the issue and discussion, checks available labels and types, and searches open and recently closed issues for the same underlying request. Two titles can share a keyword and still describe different work. When essential details are missing, the workflow asks for them. When it identifies a duplicate, it cites the matching issue.

Its output stays close to that issue. It can apply up to four existing labels from an allowed list, set at most one issue type, and post one comment for maintainers with the evidence and a next step. A label such as `needs-info` tells a maintainer what is missing. A priority label still leaves an editorial question open: which ready chapter should come first? [GitHub Next’s workflow definition, including triggers and allowed outputs](https://github.com/githubnext/agentics/blob/main/workflows/issue-triage.md)

## What happens when the producer has a slot?

Here a scheduled ChatGPT producer reads the numbered roadmap and checks live GitHub state. The two workflows in the illustration are independent examples. This producer can select a guide using the roadmap, issues, branches and PRs without a GitHub Next triage report.

| Candidate | Evidence at selection | Decision |
| --- | --- | --- |
| #310, trace an output back to its issue | First in the roadmap. PR #330 already covers it. | Skip it, even while the issue is open. |
| #311, choose the next job | Second in the roadmap. Opened December 11 UTC. Eligible and unclaimed. | Claim it for this run. |
| #301, prove an agent finished | Fifth in the roadmap. Opened December 10 UTC. | Leave it for a later slot. Among #301 and #311, an oldest-first rule would consider #301 first. |

The dates and order come from the [selection issue #311](https://github.com/databiker/the-way-we-build/issues/311), [completion-evidence issue #301](https://github.com/databiker/the-way-we-build/issues/301), [roadmap #317](https://github.com/databiker/the-way-we-build/issues/317) and [PR #330 covering #310](https://github.com/databiker/the-way-we-build/pull/330).

The worker checks authorship, title, assignment, holds and blockers. It also looks for earlier claims, existing guides and prior PRs, including drafts. Once it finds the first eligible issue, it creates a unique **remote branch** from current `main`. The remote branch `production/issue-311` records the claim so a second worker can see it. Creating a local branch alone would leave that other worker unaware. The later PR carries the guide and links back to the issue for review.

If another worker is active, the run exits. If the numbered list runs out of eligible entries, the slot stays empty. To change what gets built next, edit the roadmap order. To understand why the producer passed over a particular chapter, inspect that issue’s state, branch and PR history.
