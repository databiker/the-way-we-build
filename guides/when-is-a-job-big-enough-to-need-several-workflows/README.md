# When is a job big enough to need several workflows?

![Two rows trace a compiler finding to a merged test change, then a repeated request to verification that the tests already existed.](guide-316.png)

Before splitting a job, ask what the next worker could pick up if the first worker stopped. If both need the same unfinished draft and the same final review, keep the steps together. Split where one worker can leave an inspectable result and another can independently decide whether there is work to do.

## One finding, two different results

In GitHub’s agentic-workflows repository, a compiler quality report identified a file that lacked direct tests. Discussion Task Miner turned that finding into a work order. The new issue named the file, identified behaviors to cover and specified at least ten test cases. Someone could now implement or review that change without reopening the entire research conversation. [Discussion #13934](https://github.com/github/gh-aw/discussions/13934) · [Issue #14084](https://github.com/github/gh-aw/issues/14084) · [Peli’s project coordination account](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows-campaigns/)

The resulting PR added a dedicated test file with 11 test functions covering more than 30 scenarios, including repository checkout and runtime setup. It merged. A later issue drawn from two reports asked for the test file again. This time the worker inspected the repository and found the tests already there. Its verification PR changed zero files and closed unmerged. Both results answer a work order. Counting merged PRs alone would miss the duplicate work the second worker avoided. [Merged implementation #14129](https://github.com/github/gh-aw/pull/14129) · [Repeated request #14229](https://github.com/github/gh-aw/issues/14229) · [Verification #14418](https://github.com/github/gh-aw/pull/14418)

The dependency was the **current state of the test file**. An older report could identify a candidate, but it could not tell a later worker whether implementation was still necessary. A coordinator can check the current revision and related PRs before dispatch. The implementer can repeat that check when it actually starts. For acceptance, a reviewer compares the tests with the behaviors named in the issue. A closed record by itself says little about coverage.

## Try the split on the guide series

The editorial roadmap gives eight chapters a reading order. Treating the series as a campaign would add a series-level decision: can a reader follow the whole story from choosing an issue to operating several workflows? That decision can remain open while individual guides are reviewed. [Editorial roadmap #317](https://github.com/databiker/the-way-we-build/issues/317)

| Proposed responsibility | Work can start when | Evidence the next person can inspect |
| --- | --- | --- |
| Select a chapter | A roadmap entry is eligible and unclaimed. | Issue, position and unique claim branch. |
| Produce one guide | The issue has a distinct reader question. | A PR containing the cited explanation and committed illustration. Research and illustration can stay in one production workflow. |
| Review a chapter | The actual page is available at a named revision. | A review identifying what a reader can trace or what needs correction. If the reviewer cannot see the PNG, visual review stays outstanding. |
| Accept the series | The intended chapters are available for a reading-order check. | An editor records gaps, repetition and missing transitions, with a linked correction for each unresolved item. |

Chapter order and execution dependencies can differ. A later chapter can be drafted while an earlier one awaits review. A visual reviewer, however, needs the actual illustration. Splitting there lets a reviewer retry inspection without regenerating the guide. The producer and reviewer can exchange a PR and commit rather than reconstructing a conversation. [Guide handoff example](https://github.com/databiker/the-way-we-build/pull/343) · [Observed visual-review gap](https://github.com/databiker/the-way-we-build/pull/344)

Across repositories, another decision arises: who owns the shared workflow, where is it allowed to run, and are its results worth the cost? GitHub Next’s Central Agentic Ops research prototype brings activity, costs and available outcomes together for that decision. A single book can begin with linked work orders and an editor who can judge the assembled result. [Central Agentic Ops](https://githubnext.com/projects/central-agentic-ops/)
