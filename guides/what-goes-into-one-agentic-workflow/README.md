# What goes into one agentic workflow?

![An issue moves from an Actions event to a Copilot triage decision and a separate job that applies a label and posts a comment. Above the run, the maintained Markdown compiles into the workflow GitHub executes.](guide-312.png)

Open the two files side by side. The short one tells you what the maintainer wants the agent to judge. The long one tells you which job can turn that judgment into a change someone else sees. TDengine installed GitHub Next’s issue-triage example and selected Copilot as its engine. Both installed files below are pinned to the same TDengine commit, and the compiled file records the upstream revision it came from. [Upstream example](https://github.com/githubnext/agentics/blob/b0e9cfd3a20372ce7fe0462bb7bbca2272df4a88/workflows/issue-triage.md) · [Installed Markdown](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.md) · [Compiled workflow](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.lock.yml)

## Before an issue opens

Start at the top of the Markdown. Its configuration names the events (an issue opens or reopens), read permissions, GitHub issue tools, web fetching, and the permitted outputs. Below the configuration, the prose asks the agent to read the report, look at existing labels, consult comments and related issues, and explain what maintainers should look at next. The maintainer can change the questions in that prose. Changing the permitted actions means editing the configuration. Running `gh aw compile` turns the definition into `issue-triage.lock.yml`, the workflow GitHub Actions runs. [Installed Markdown](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.md) · [GitHub Agentic Workflows](https://github.github.com/gh-aw/)

## Follow one proposed label

Suppose a reporter asks for a feature and leaves its intended use unclear. The illustration shows one possible response, using `enhancement` as an example of an existing repository label.

| Follow the issue | Who makes the decision? | Where to look |
| --- | --- | --- |
| An issue opens | GitHub matches the event to the workflow. The event supplies the issue number. | The trigger in both files |
| The event passes the access check | The compiled workflow checks the event actor against its configured roles (admin, maintainer or write). An issue from someone outside those roles can open without starting agent triage. | The membership step in `pre_activation` and the downstream activation condition |
| The report reaches Copilot | The agent weighs the report, discussion and related issues. It chooses a suitable existing label and drafts a question to clarify the use case. | The Markdown instructions and the compiled `agent` job |
| The agent proposes a change | The agent job runs on an Ubuntu runner with read permissions. It records requested actions as structured output. | `permissions` and `GH_AW_SAFE_OUTPUTS` in the agent job |
| The proposal reaches the issue | A separate `safe_outputs` job depends on the agent and a successful detection check. It has issue-write permission and handles configured actions, including a comment and up to five labels. | The job’s `needs`, condition and permissions, then the issue timeline |

The installed version tells the agent to choose from repository labels and caps label additions at five. It does not hard-code five label names. The [GitHub Next version used in the factory-selection comparison](https://github.com/githubnext/agentics/blob/578e0e0ea6291fed42a36d3fd46cec6a0e86afd8/workflows/issue-triage.md) caps additions at four. Four and five are settings in two different workflow versions. That distinction matters when a reasonable recommendation fails to appear on the issue. First check whether the run activated. If it did, inspect what the agent proposed, then whether the output job ran and could apply it. [Compiled jobs](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.lock.yml) · [Output configuration](https://github.com/taosdata/TDengine/blob/95a2f98e229bbbcc6f61e7d025908be9093573c9/.github/workflows/issue-triage.md)

## Find the host before looking for the run

For TDengine triage, open **Actions**, find the issue-triage run associated with the event, inspect the agent and output jobs, and compare their results with the labels and comment on the triggering issue. For this book’s producer, a scheduled ChatGPT task hosts the run. GitHub holds the issue, claim branch, committed illustration and review PR. A guide PR is evidence of delivery. Its presence alone does not establish that GitHub Actions hosted production. [TDengine workflow runs](https://github.com/taosdata/TDengine/actions/workflows/issue-triage.lock.yml) · [Example guide delivery](https://github.com/databiker/the-way-we-build/pull/334)
