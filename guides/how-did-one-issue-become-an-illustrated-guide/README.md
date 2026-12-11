# How did one issue become an illustrated guide?

![An open dossier traces PR 309 through its two changed files and commit to issue 295. A drafting bench shows production in ChatGPT. An inspection press shows the GitHub Actions results.](guide-310.png)

Open the finished VS Code restart illustration in [its original commit](https://github.com/databiker/the-way-we-build/blob/9a2812561c6e4678bdbc7e65b89f12333834b94d/guides/what-survives-a-vs-code-restart/guide-295.png). It asks an engineer to make a decision after a restart: inspect the destination before repeating a write. Where did that question come from, and which parts of the answer did anyone actually check?

## Read the change backward

| Evidence, in Pacific time on December 10, 2026 | What you can establish |
| --- | --- |
| [PR #309](https://github.com/databiker/the-way-we-build/pull/309), opened 7:36:21 PM | The producer proposed merging `production/issue-295` into `main`. The description links the work to #295. As checked December 11, the PR was open for review. |
| [Commit 9a28125](https://github.com/databiker/the-way-we-build/commit/9a2812561c6e4678bdbc7e65b89f12333834b94d), recorded 7:36:06 PM | The change contains two files. The README explains the behavior and cites VS Code documentation. The PNG is the artwork a reviewer can inspect independently of the prose. |
| [Issue #295](https://github.com/databiker/the-way-we-build/issues/295), opened 11:56:09 AM | The scout recorded a question, a release-note source and a proposed experiment. That identifies the job. The issue’s creation time is not when production began. |

The scout and producer had different decisions to make. The scout recognized a recurring engineering problem in release notes. The ChatGPT-hosted producer turned that question into a sourced explanation and chose how to draw the difference between a resumed task and an outstanding approval. GitHub records the resulting files and their history. The PR reports visual inspection and comparison of the original image with the committed bytes. The public diff alone cannot reconstruct the generation session.

## Read the checks literally

The [guide validation job](https://github.com/databiker/the-way-we-build/actions/runs/48707049676) checked titles, local links and artwork. The [reading-site workflow](https://github.com/databiker/the-way-we-build/actions/runs/48707049659) built the site and saved the result. Its Pages deployment job was skipped. A green build therefore supports a specific claim: the site could be built from this change. To decide whether the guide teaches the right behavior, open the artwork and compare it with the cited release notes. The PR identifies the CSV exercise as untested in a live editor.

GitHub Next explores which recurring repository jobs benefit from an agent’s judgment. Its [Agentic Workflows project](https://githubnext.com/projects/agentic-workflows/) hosts that work in GitHub Actions. In this case, ChatGPT hosted guide production and Actions ran the checks. Looking at the job steps reveals which service did which work.

The miniature in the dossier is an illustrated interpretation. The commit link above opens the original reviewed asset.
