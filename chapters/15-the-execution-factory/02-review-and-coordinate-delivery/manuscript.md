# Review and coordinate delivery

**Status:** Draft outline

Apply proportionate review, quality gates and repeatable orchestration.

### 12.13 · Pull requests and quality gates

An engineer submits an updated blueprint for inspection before it becomes the official design. Changes enter the shared baseline through a review and integration process. A pull request proposes merging a branch. Reviews, branch policies and automated checks provide safeguards before integration; required evidence varies by risk.

Open a sandbox PR, review the diff, confirm linked work and acceptance evidence, and observe policy results before merging.

Review the change and its evidence, not just the agent's summary.

### 12.14 · Automation and orchestration

The dispatcher uses reliable signals and standard routes instead of asking every worker to check every task manually. Coordinate repeated activities without confusing automation with accountability. Automations can detect events, run checks, route work or report exceptions. Humans define ownership, boundaries and approval gates for consequential changes.

Identify one repetitive, low-risk handoff or check. Design its trigger, input, output, failure path and responsible owner.

Automate repetitive coordination while keeping responsibility explicit.

[Chapter overview](../README.md) · [Next section](../03-close-the-loop/manuscript.md)
