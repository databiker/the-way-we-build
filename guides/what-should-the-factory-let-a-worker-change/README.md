# What should the factory let a worker change?

![A read-only agent proposes two changes to a GitHub issue. The output job can post a comment. It has no handler for closing the issue. Below, a guide producer opens a PR and a reviewer decides whether to merge.](guide-313.png)

A triage worker reads a report and wants to ask the author a question. It might also conclude the report is resolved. Should either judgment let it change the issue? TDengine’s installation of GitHub Next’s triage workflow gives different answers to those two requests. [Published workflow at the installed upstream revision](https://github.com/githubnext/agentics/blob/b0e9cfd3a20372ce7fe0462bb7bbca2272df4a88/workflows/issue-triage.md)

### Follow the comment to the job that writes it

1. **The agent proposes.** The compiled GitHub Actions workflow gives the Copilot agent job read permissions. It can inspect the issue and prepare a structured request to post a comment. The issue has not changed yet.
2. **A separate job applies the request.** The maintained Markdown enables `add-comment`. In the compiled workflow, the `safe_outputs` job depends on the agent and a successful detection check. Its credential has `issues: write`. An enabled handler can use that permission to put the comment on the issue.
3. **Try the other ticket in the picture.** Suppose the agent wants to close the issue instead. The installed configuration exposes two kinds of output, adding labels and adding a comment. Neither closes an issue. A sentence recommending closure can reach a maintainer as a comment, while the issue itself stays open.

The two tickets illustrate possible outcomes, not a recorded run. To audit another workflow, read its output list, then find the job that holds write permission in the compiled file at the **same revision**. The permission tells you what the credential can do. The handler tells you which of those operations this workflow offers the agent. [Installed definition](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.md) · [Compiled jobs and permissions](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.lock.yml) · [Safe outputs reference](https://github.github.com/gh-aw/reference/safe-outputs/)

### Where should a guide producer stop?

For this book, the producer needs to create a branch, commit an illustration and open a pull request. Those changes give a reviewer something concrete to inspect while the published branch still points to its previous commit. The reviewer can request a more legible illustration or decide to merge. The preceding chapter’s PR shows that handoff. [Guide PR #337](https://github.com/databiker/the-way-we-build/pull/337)

“Leave the PR open” instructs the producer. Enforcing that division requires a control outside its reasoning. For example, GitHub can require an approving review before a protected branch accepts a merge. To establish enforcement for a particular producer, inspect the applicable branch rules, its identity and any bypass rights. An open PR alone demonstrates only where that run stopped. [GitHub’s protected branch settings](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

### Three controls that answer different questions

| Question | Where to look |
| --- | --- |
| Where would the write go? | In the book’s Fabric example, the connection identity selects a mapped workspace. Fabric separately checks that identity’s permission at the destination. [Identity and workspace guide](../how-does-the-workshop-know-where-to-work/README.md) |
| Which tool can this session call? | Removing a tool from the agent’s menu narrows its choices. To determine whether the account still has access, check the connection and service permissions separately. [Companion question #298](https://github.com/databiker/the-way-we-build/issues/298) |
| Can this runtime stop a call before it runs? | In a VS Code agent session with a configured `PreToolUse` hook, the host invokes the hook before a tool call and can act on a denial. TDengine’s example uses a separate Actions output job for its issue write. [VS Code agent hooks](https://code.visualstudio.com/docs/agent-customization/hooks) |

When deciding what a worker may change, pick one real action and trace it all the way to the credential, handler and destination. That shows exactly where to narrow its authority while keeping useful work possible.
