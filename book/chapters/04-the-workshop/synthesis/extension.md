# Where should the next reliability check live?

Put the check where software has the evidence and can still stop the action. A language model proposes a tool call. The [harness](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) runs the loop that checks permissions, calls the tool and returns the result. In [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills#using-agent-skills), invoking a [skill](../research/560-skill-and-harness.md) gives the model instructions. Existing approvals can still permit a command without a prompt. Both guides were checked December 15, 2026.

Use an [extension point](../research/558-extension-points.md) to add a check to the existing loop. Build your own loop if a required decision lies beyond your control or measured gains justify the upkeep.

## Try changing a commit after approval

Suppose an agent may merge [only the commit a maintainer approved](../research/622-systems-engineering.md). Give just one tool merge access. Have it verify the [approval](https://docs.github.com/en/rest/pulls/reviews?apiVersion=2026-03-10#list-reviews-for-a-pull-request) and pass the reviewed `commit_id` as `sha` to GitHub’s [synchronous merge endpoint](https://docs.github.com/en/rest/pulls/pulls?apiVersion=2026-03-10#merge-a-pull-request) (REST API 2026-03-10).

Try two otherwise mergeable pull requests in a test repository. Leave one unchanged and expect HTTP `200` and a merge. On the second, push a new commit between approval lookup and merge. Expect HTTP `409` and an open request. Log run IDs, tool calls and responses. Replay with the same model and budget, varying one thing at a time.

| What you observe | Where to intervene |
| --- | --- |
| The model proposes the wrong pull request. | Vary the skill instructions. Compare proposals across repeated trials. |
| The outgoing request omits the approved ID. | Fix the tool that constructs the request. |
| The same run permits another merge call after `409`. | Change the [loop’s stopping rule](../research/559-building-or-extending.md). |
| A new run automatically retries the merge. | Change the [scheduling rule](../research/562-orchestration.md) to wait for fresh approval. |
| The system counts the open request as merged. | Validate the result against repository state. |

## What earns its place?

The [scaffold](../research/481-agent-scaffold.md) and [custom harness](../research/561-build-your-own.md) notes cite the same [SWE-agent experiment by Yang and colleagues (2024, Table 3)](https://papers.nips.cc/paper_files/paper/2024/file/5a7c947568c1b1328ccc5230172e1e7c-Paper-Conference.pdf#page=6). On 300 SWE-bench Lite tasks, GPT-4 Turbo resolved 18% with the editor’s error check and 15% without it. Replacing the loop remains untested here.

[Remove an optional reviewer](../research/482-overengineering.md) if repeated trials without it save time, keep routine success within a preset tolerance and still block every stale approval tested.
