# Chapter 15 · The execution factory

**Draft lesson outline.** The reader has a dependency-aware plan rather than an isolated backlog. Pick up approved work whose prerequisites are satisfied, use the shared workshop to implement and review it, and verify its behavior in the intended environment. Update the work record and platform state so that subsequent execution and planning can rely on current evidence.

**Learner's question:** How can engineers and agents repeatedly deliver eligible work and demonstrate that it is done?

### 12.12 · The execution factory

**Teaching point:** An engineer or agent can execute an approved work order through the shared workshop.

**Definition:** Select eligible work using current dependency status, claim ownership, discover repository guidance and skills, use the appropriate branch, implement the bounded change and collect acceptance evidence. Recheck prerequisites and escalate ambiguous or blocked work rather than bypassing them.

**Story example:** After access is verified, the shortcut task becomes eligible. Two independent tasks can run in separate contexts while a dependent transformation waits.

**Practical check:** Have two fresh agent sessions inspect a synthetic ADO graph. Assign distinct ready tasks, confirm that neither attempts a blocked task, and inspect their changes and evidence.

**Takeaway:** The factory repeatedly moves ready work through the workshop.

### 12.13 · Pull requests and quality gates

**Teaching point:** Changes enter the shared baseline through a review and integration process.

**Definition:** A pull request proposes merging a branch. Reviews, branch policies and automated checks provide safeguards before integration; required evidence varies by risk.

**Story example:** An engineer submits an updated blueprint for inspection before it becomes the official design.

**Practical check:** Open a sandbox PR, review the diff, confirm linked work and acceptance evidence, and observe policy results before merging.

**Takeaway:** Review the change and its evidence, not just the agent's summary.

### 12.14 · Automation and orchestration

**Teaching point:** Coordinate repeated activities without confusing automation with accountability.

**Definition:** Automations can detect events, run checks, route work or report exceptions. Humans define ownership, boundaries and approval gates for consequential changes.

**Story example:** The dispatcher uses reliable signals and standard routes instead of asking every worker to check every task manually.

**Practical check:** Identify one repetitive, low-risk handoff or check. Design its trigger, input, output, failure path and responsible owner.

**Takeaway:** Automate repetitive coordination while keeping responsibility explicit.

### 12.15 · Close the loop with production evidence

**Teaching point:** Completed code and deployed behavior are different kinds of evidence.

**Definition:** After implementation and review, verify the deployed asset, identity, data contract and model parity as applicable. Link the work item to code and validation evidence; update the asset inventory and backlog state. Subsequent planning reconciles this updated state.

**Story example:** A merged shortcut definition is not enough to unblock a transformation if the shortcut is not yet deployed and readable through the intended identity.

**Practical check:** Trace a training change from commit to deployment and runtime verification. Update its work record only to the state supported by evidence, then re-evaluate downstream readiness.

**Takeaway:** Every completed change becomes trustworthy context for the next one.

**Bridge to [Chapter 16](16-the-optimization-factory.md).** How do we systematically improve the existing codebase and architecture over time?
