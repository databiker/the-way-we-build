# Build an engineering agent factory

[Why this book exists](../README.md#why-this-book-exists) · The ticket repair is one way to explore the operator’s changing role. The same question travels to a data pipeline, a code review or the production of this book.

## Start with a question you actually have

If you have just watched a coding agent work, begin with [the reader’s questions](https://github.com/databiker/the-way-we-build/issues/393). You can enter from an activity line, an unfamiliar setting or a decision about whether to trust an answer. The [skill and search lesson](../lessons/skill-loaded/illustrated-lesson/) assumes no Git, programming or installation experience.

Start with [what a coding agent is](https://github.com/databiker/the-way-we-build/issues/394) and [what you still own](https://github.com/databiker/the-way-we-build/issues/395). Come back to the second question when you can trace one answer, when you can check a proposed change and when you have to decide whether to let that process run again. The linked issues track questions for future chapters.

## Practice on a shared project

A support agent pastes a ticket title. It wraps onto two lines. The automated check is green. Would you accept the change?

[Try the case](project/) · [Inspect the evidence](project/review/) · [See all 19 targets](map.csv) · [Audit the existing book](audit.md) · [Commission a lesson](../.github/skills/create-lesson/book.md)

**The reader is the operator.** By the end, another maintainer should be able to take your repository, give it an eligible issue and obtain a tested, independently reviewed change or a justified decision to stop. You should be able to recover a failed handoff, show what improved, and decide whether to keep the automation.

A factory is useful when the next piece of work can follow that same path. In this book the product is a support application. The factory is the repeatable way the team changes it. A human owns the decision to accept a change.

## Begin at the review desk

Run [T-17](project/ISSUE.md) in a prepared workshop. The scanner groups both ticket forms with shipping labels. The three functions do the same thing today. Only two belong to the Support team. There are two tempting repairs. One leaves a caller behind. The other breaks a different team’s promise. Both pass eight of nine checks.

First inspect a finished run. Then take the process apart and rebuild it. The work order and its user are present before we teach any model mechanics. Measure the initial result on day one. Revisit it after changing how the factory works.

## One project in six chapters

This is the proposed production order. The [four-section published catalog](../site/reading-order.json) remains available while the book is being developed. A target describes a decision the reader must be able to make. It may take one or several pages.

| Chapter | Decisions in reading order | What passes to the next chapter |
| --- | --- | --- |
| 1 · The Operator | **O1** Reproduce the user’s problem. **O2** Divide the work among scanner, agent and maintainer. **O3** Decide whether it should recur. | An incident note, delegation boundaries and an initial measurement. |
| 2 · The Worker | **W1** Investigate a match. **W2** Understand the context window. **W4** Follow a skill from discovery to the evidence it calls for. **W3** Start a fresh session without inheriting a conclusion. | A list of candidate changes with source locations, evidence and unresolved questions. |
| 3 · The Work | **T1** Scope the issue. **T2** Design a test that catches two different wrong fixes. **T3** Decide what would count as complete. | A work order with acceptance cases, non-goals and a review standard. |
| 4 · The Workshop | **S1** Put instructions and checks where they will take effect. **S2** Restrict the destination and permitted operations. **S3** Reproduce a change from a clean copy. | A prepared branch, a repeatable command, a candidate patch and a receipt. |
| 5 · The Factory | **F1** Select an eligible request. **F2** Hand off the exact revision for independent review. **F3** Recover after a write without duplicating it. | A reusable route from issue to reviewed change, with a record of what happened on retry. |
| 6 · Continuous Improvement | **I1** Measure comparable work. **I2** Change one check and repeat. **I3** Give a different maintainer a fresh request. | A decision to keep, change or retire the workflow, backed by the evidence and the remaining risks. |

[The master map](map.csv) names the question, decision, artifact, observable check, likely misconception and research question for each target. The reader can follow the chapters in order. The dependency column identifies what a lesson actually needs. For example, T1 can start after the incident and candidate list. S2 can proceed while S1 is being written. A new lesson can reuse an earlier receipt instead of reteaching the whole chain.

```mermaid
flowchart TD
    O1["O1 Reproduce"] --> O2["O2 Delegate"]
    O2 --> O3["O3 Baseline"]
    O2 --> W1["W1 Compare code"]
    W2["W2 Understand context"]
    W4["W4 Trace a skill and a tool result"]
    W1 --> T1["T1 Scope the issue"]
    W2 --> W3["W3 Recheck state"]
    W2 --> T2["T2 Challenge fixes"]
    T1 --> T2
    W2 --> S1["S1 Supply context"]
    T1 --> S1
    T1 --> S2["S2 Limit actions"]
    W3 --> T3["T3 Set acceptance"]
    T2 --> T3
    S1 --> S3["S3 Reproduce a patch"]
    S2 --> S3
    T2 --> S3
    O3 --> F1["F1 Select work"]
    S3 --> F1
    F1 --> F2["F2 Review"]
    T3 --> F2
    F2 --> F3["F3 Recover"]
    F2 --> I1["I1 Measure"]
    I1 --> I2["I2 Compare"]
    I2 --> I3["I3 Transfer"]
    F3 --> I3
```

The diagram omits edges already implied through another step. The map and its ordering are editorial judgments. An earlier artifact is a hard dependency when the next task needs it. Teaching the Worker before the full Work chapter is a preference. The scanner case can support both. Readers with a real scoped issue can enter at T2 after demonstrating W2.

## Entry checks

These checks are for the hands-on project. You can read the investigation and the worked review without installing anything. The [Git sequence](https://github.com/databiker/the-way-we-build/issues/407) begins with a folder and ends with a proposed change. The [Python question](https://github.com/databiker/the-way-we-build/issues/115) tracks a needed introduction to reading code. Until these foundations are taught and tested, record those assumptions when reporting project results.

<details><summary>The branch moved since yesterday. What should a reviewer ask for?</summary>

The candidate commit and its base. A branch name can move. A diff shows what changed between two revisions. Start with the [GitHub PR example](../guides/what-proves-an-agent-finished-a-github-issue/) and practice comparing two commits. If the opening chapter teaches this directly, move it out of the entry checks.

</details>

<details><summary>The terminal shows 6/9 and exits with code 1. Did the command run?</summary>

Yes. In this lab it ran and identified three failing examples. Check the reported inputs before changing code. Use the [lab instructions](project/) to rehearse a failing and a passing command. This becomes taught material once the reader can reproduce both with guidance.

</details>

<details><summary>A PR was opened and its checks passed. Has the user received the change?</summary>

The proposal is available for review. A merge, deployment and a check of the user’s task are separate facts. Follow [issue 295](../guides/how-did-one-issue-become-an-illustrated-guide/) if that distinction is unfamiliar. Retire this probe once the opening exercise teaches the distinction.

</details>

## What counts as progress?

| Level | What the operator can demonstrate |
| --- | --- |
| Emerging | Names the user, reproduces the failure and points out what the green check missed. |
| Developing | Uses a prepared workshop to scope a change, reject both wrong patches and identify the evidence a reviewer needs. |
| Independent | Sets up the workflow, hands a named revision to a fresh reviewer, preserves the other team’s behavior and reconciles an interrupted run. |
| Extending | A second maintainer handles a new request with the same process. The operator compares outcomes and costs, documents a failure and changes or retires a weak step. |

A high score on a context quiz cannot substitute for a working handoff. Independent and extending require an observed run and a review record. The [local trials](project/review/) cover two implementations, independent review and recovery from a missing note. A hosted factory, concurrent retries and a human learner trial remain open.

## What to produce first

1. **O1** opens on the misleading green check. Show the operator holding the change, reproducing the user’s problem and asking for evidence. [Opening brief](examples/O1.md).
2. **O2 and W1** build on [Peli’s scanner and agent](../guides/when-does-matching-code-belong-together/). Use the actual scanner output and ask which functions may safely share a change. Establish O3’s baseline before unattended work.
3. **W2** turns the earlier search experiment into optional supporting material. Readers can begin here with a conversation. They learn what fits in one response and how to write an instruction for the next one. [Engineering brief](examples/W2.md).
4. **W4** starts from the two activity lines and asks what the reader would trust. [Open the illustrated investigation](../lessons/skill-loaded/illustrated-lesson/).

The [audit](audit.md) gives every existing page a destination. The [methods and licenses](../.github/skills/create-lesson/references/README.md#designing-the-engineering-field-guide) identify the original work. This curriculum adapts Gareth Manning’s educational materials for engineering and is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
