# What proves an agent finished a GitHub issue?

![Evidence for issue 295 and PR 309. Two checks passed, the automated reviewer could not inspect the illustration, and the PR was still open. The owl asks which requirement each check proves.](guide-301.png)

Issue #295 asks for a guide that helps a reader decide whether to resume, verify or retry after a VS Code restart. PR #309 delivers a guide and an illustration. At inspection on December 11, 2026, two workflows had passed. The automated reviewer also left a precise reason for another person to look: it had no image input. Both facts can be true on the same commit. [Issue #295](https://github.com/databiker/the-way-we-build/issues/295) · [PR #309](https://github.com/databiker/the-way-we-build/pull/309) · [Reviewer’s comment, paraphrased in the illustration](https://github.com/databiker/the-way-we-build/pull/309#pullrequestreview-6292487567)

## Read the evidence one question at a time

| Question | What the record establishes | Who can decide or act |
| --- | --- | --- |
| Was something produced? | The PR links #295. Its head commit contains the guide and PNG. The author reports a byte-for-byte match with the original. | A producer can record the paths, revision and hash. A reviewer can open the same files. |
| What was checked? | The reading-site workflow and guide-validation workflow both succeeded on that revision. The author checked the CSV exercise against documentation and disclosed that it was not run in a live editor. | Automation can record the named checks and conclusions. A live-restart claim would need a recorded trial. |
| What did review cover? | The author reports inspecting the image. The automated reviewer submitted a comment and explicitly left visual inspection to a human. | A reader can open the PNG and try to explain how to handle an edit whose result never appeared in chat. A reviewer can record what they observed. |
| Did the change land? | The PR targeted `main` and remained open at inspection. Its closing keyword identified the issue it would close on merge to the default branch. | GitHub records the merge and can close the linked issue. A maintainer decides whether to merge under the repository’s rules. |
| Was the requested outcome met? | The guide provides a decision and an exercise. The issue describes a live trial as a suggested test. Acceptance depends on whether the delivered explanation meets the stated reader goal. | The person accountable for the issue compares each requirement with evidence and records acceptance or the specific gap. |

[Files at the inspected revision](https://github.com/databiker/the-way-we-build/tree/9a2812561c6e4678bdbc7e65b89f12333834b94d/guides/what-survives-a-vs-code-restart) · [Reading-site run](https://github.com/databiker/the-way-we-build/actions/runs/48707049659) · [Guide-validation run](https://github.com/databiker/the-way-we-build/actions/runs/48707049676) · [GitHub’s closing-keyword behavior](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

## Apply the same test in Azure DevOps

Microsoft’s Copilot app preview supports a coding session creating an Azure Repos branch, committing changes and opening a PR. Microsoft separately recommends the Azure DevOps Remote MCP Server for additional tools. Before automating a Boards update, verify that the session exposes the relevant work-item operation and that its connected identity can use it. A PR link identifies the associated work item. A required build policy records a validation result. Neither answers a business criterion that the build never exercised. [Copilot app support](https://docs.github.com/en/copilot/how-tos/github-copilot-app/manage-azure-devops-work) · [Microsoft’s preview announcement](https://devblogs.microsoft.com/devops/azure-devops-integration-with-the-github-copilot-app-public-preview/) · [Azure Repos branch policies](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops)

- **Linked PR, failing required build.** Record the PR, tested commit and failed build on the work item. Keep validation outstanding. A later commit needs its own result.
- **Merged PR, one of two criteria covered.** Record the merge and evidence for the first criterion. Leave the second open for its owner, even if a closing rule has already changed the tracker state. If the scope changes, record that decision explicitly.

A useful completion note fits in one sentence per requirement: what someone needed to be able to do, which revision demonstrates it, and who or what checked it.
