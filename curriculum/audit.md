# What can we teach from the existing work?

[Book plan](README.md) · [Targets](map.csv) · [Practice repository](project/) · [First engineering trial](project/review/)

The starting inventory is [the lesson branch at cedd88e](https://github.com/databiker/the-way-we-build/tree/cedd88e6effabb70c0027a5a8d0663d7fff33aef). The [catalog](../site/reading-order.json) has 14 main readings and 17 related guides in four sections. Two assembled lessons are separate. A book reviewer identified the operator’s decisions before looking at these titles and then read the 31 guide pages, both assembled lessons and their reviews. This is a curriculum audit. It does not certify every claim, pixel or link to an external resource.

**The gap is doing the work.** A reader could already follow an issue to a PR and explain why delivery left review outstanding. The collection did not give them a common codebase where they could reproduce a user problem, challenge a plausible patch and pass the result to someone else. Use that project after Part I. Preserve the excellent evidence in the guide-production stories as a second domain.

## How to use the inventory

Each row gives the primary teaching destination. **Use** means teach the existing case, with a project check. **Adapt** means preserve the mechanism and change the task. **Combine** means give the example a place inside another lesson. **Reference** keeps optional depth accessible. None of these decisions deletes a page or claims that a reader has mastered a task.

| Existing guide | Target | Decision | Evidence and next use |
| --- | --- | --- | --- |
| [Matching code and Peli’s scanner](../guides/when-does-matching-code-belong-together/README.md) | O2 | Use | Promote this from related reading. The two ticket forms and the independent deadlines supply the project’s positive case and counterexample. |
| [What makes a good agent?](../guides/what-makes-a-good-agent/README.md) | O2 | Adapt | Keep the distinction between a model’s choice and a tool’s result. Have the maintainer decide who can change the rule. |
| [The workshop and the factory](../guides/the-workshop-and-the-factory/README.md) | O3 | Adapt | Keep the shared shortcut example. Ask when repeating a single repair warrants a workflow. |
| [Agent? Agent? Agent?](../guides/agent-agent-agent/README.md) | W3 | Adapt | A new role at the same desk can share assumptions. Give a clean reviewer only the issue and revision. Keep the empty-export bug as a transfer case. |
| [What is context?](../guides/what-is-context/README.md) | W2 | Combine | The cabin rule makes access versus inclusion visible. Use as a short lead-in to tracing a repository rule. |
| [Anatomy of context](../guides/anatomy-of-context/README.md) | W2 | Combine | Use the desk and the limited space in the trace. Avoid another full introduction to the context window. |
| [Ferry example](../guides/anatomy-of-context-ferry/README.md) | W2 | Reference | The bicycle changes the answer. Keep as optional non-code practice. |
| [How an agent reads a file](../guides/how-does-an-ai-agent-read-a-file/README.md) | W2 | Use | The same installation line arrives by two routes. Ask which receipt identifies the route and what it cannot prove. |
| [Embeddings](../guides/how-do-embeddings-work/README.md) | W2 | Reference | Consult if the lookup missed differently worded material. Numeric representation is unnecessary for the first repair. |
| [Debugger snapshots](../guides/debugger-snapshots/README.md) | W3 | Reference | A captured zero survives a live change to eight. Use for a stale evidence drill. |
| [Retiring a rule](../guides/retiring-a-rule/README.md) | W3 | Use | Resolve the npm and pnpm conflict by finding the obsolete source. Apply the same test to changed ownership rules. |
| [What follows a work order?](../guides/what-happens-after-i-give-an-ai-agent-a-work-order/README.md) | T1 | Adapt | The shortcut case distinguishes an existing match, a conflict and denied access. Put the same stop cases in the issue. |
| [One issue became a guide](../guides/how-did-one-issue-become-an-illustrated-guide/README.md) | T3 | Combine | Keep the trace from issue 295 to PR 309 as the first half of a single evidence exercise. |
| [Proof of completion](../guides/what-proves-an-agent-finished-a-github-issue/README.md) | T3 | Use | Complete the 295 case. The build passed but the reviewer could not inspect the illustration. Ask which verdict the evidence supports. |
| [Anatomy of a harness](../guides/anatomy-of-an-agent-harness/README.md) | S1 | Adapt | Locate the component that selects context and the one that checks a tool call. Change only the component implicated by the trace. |
| [Harness, call 7](../guides/anatomy-of-an-agent-harness/call-7/README.md) | W2 | Use | Match the request to its tool result and identify what the next model call received. Pair with the file-reading guide. |
| [Anatomy of a skill](../guides/anatomy-of-an-agent-skill/README.md) | S1 | Combine | Keep the progression from discovery to instructions to supporting files inside the workshop exercise. |
| [What makes a good skill?](../guides/what-makes-a-good-skill/README.md) | S1 | Use | Test discovery separately from execution. Ask which repeated operation deserves a reusable procedure. |
| [Custom agent](../guides/what-makes-a-good-custom-agent/README.md) | S2 | Adapt | Contrast shared instructions with different tools. Give the reviewer read access and identify who can apply a patch. |
| [Workshop destination](../guides/how-does-the-workshop-know-where-to-work/README.md) | S2 | Reference | Proposed Fabric identity routing illustrates stopping on an unknown destination. A deployed control is still unproven. |
| [Guide to context engineering](../guides/guide-to-context-engineering/README.md) | S1 | Reference | Keep retrieval and ranking details for a search-specific diagnosis. |
| [Anatomy of context engineering](../guides/anatomy-of-context-engineering/README.md) | W2 | Combine | Trace one selected passage beside the call receipt. Keep a single required context exercise. |
| [Fabric query templates](../guides/fabric-data-agent-query-templates/README.md) | S1 | Reference | A fixed calculation and variable region show where a deterministic template fits. Optional data engineering extension. |
| [What may a worker change?](../guides/what-should-the-factory-let-a-worker-change/README.md) | S2 | Use | Move before unattended writes. Inspect the enabled handler and the job holding permission on the same revision. |
| [Who selects work?](../guides/who-decides-what-the-factory-builds-next/README.md) | F1 | Use | Separate eligibility from order. An already covered request should reach a documented no-change decision. |
| [One agentic workflow](../guides/what-goes-into-one-agentic-workflow/README.md) | F1 | Use | Trace the trigger, agent judgment and separate label write. Identify the handoff before expanding the workflow. |
| [Several workflows](../guides/when-is-a-job-big-enough-to-need-several-workflows/README.md) | F1 | Use | Promote the compiler case. Compare the merged test change with the repeat request verified without changing files. |
| [A second workflow](../guides/how-does-a-second-workflow-pick-up-where-the-first-stopped/README.md) | F2 | Adapt | A saved bookmark points to durable evidence. Ask the next worker to recheck the actual revision before accepting it. |
| [Retrying a work order](../guides/retrying-a-work-order/README.md) | F3 | Use | Run the existing SQLite interruption trial. Carry its read-back lesson to the proposed PR and discuss concurrent attempts. |
| [VS Code restart](../guides/what-survives-a-vs-code-restart/README.md) | F3 | Combine | Keep the file-versus-receipt distinction with the retry exercise. Local resumption and remote effects require different evidence. |
| [A better factory](../guides/how-do-we-know-the-factory-is-getting-better/README.md) | I1 | Adapt | The three-PR cohort exposes a blind reviewer. Keep its denominator and time boundary. Run a paired intervention before claiming improvement. |

## Illustrated lessons

| Existing lesson | Target | Decision | What the review establishes |
| --- | --- | --- | --- |
| [What is a model?](../lessons/chapter-01/01-model-choice/illustrated-lesson/README.md) | B4 | Use | Follow a prediction, recognize model families and choose for the task. |
| [What exactly have I opened?](../lessons/chapter-01/01-window/illustrated-lesson/README.md) | B1 | Use | Tell a selection from evidence that a file was read. |
| [What is GitHub Copilot?](../lessons/chapter-01/02-copilot/illustrated-lesson/README.md) | B2 | Use | Choose where to ask about a report and how to reopen the work. |
| [What is a coding agent?](../lessons/chapter-01/03-agent/illustrated-lesson/README.md) | B3 | Use | Use the missing letter to explain how a tool result can change the next step. |
| [Earlier model reading](../lessons/chapter-01/04-model/illustrated-lesson/README.md) | B4 | Reference | Supply a missing local definition while keeping the model fixed. |
| [What is a harness?](../lessons/chapter-01/05-harness/illustrated-lesson/README.md) | B5 | Use | Trace the approval decision, file read and possible return of text to the model. |
| [What has already been configured for me?](../lessons/chapter-01/06-settings/illustrated-lesson/README.md) | B6 | Use | Find the wrong folder before asking the question. |
| [Earlier combined opening](../lessons/before-i-type/illustrated-lesson/README.md) | P1 | Reference | Keep the earlier draft and its reader trial for comparison. |
| [What does a model know?](../experiments/context-illustration-comparison/illustrated-lesson/README.md) | W2 | Adapt | The booking example separates access, inclusion and use. AI readers demonstrated 6/7 checks. Replace the central task with diagnosis of an actual proposed change. |
| [Search lost the rule](../experiments/context-engineering/lesson-02/illustrated-lesson/README.md) | W2 | Reference | Preserve the search and ranking explanation. The source audit found 17/17 direct matches. A simulated reader met 13/17 checks. Neither measure tests whether a maintainer can identify the right repository intervention. |
| [What is context engineering, and how do I do it?](../lessons/context-window/illustrated-lesson/README.md) | W2 | Use | Design the inputs a harness supplies and check reliability across work orders. |
| [Copilot loaded a skill and searched Microsoft Learn](../lessons/skill-loaded/illustrated-lesson/README.md) | W4 | Use | Have the reader inspect a public procedure, check a platform rule and ask for the remaining evidence before signing off on a report. No Git needed. |

The earlier lesson numbers belong to the context experiment. The [W2 brief](examples/W2.md) now teaches context engineering directly. Keep the earlier 11/11 test, the [12/17 comparison and 13/17 rerun](../experiments/context-engineering/lesson-02/curriculum/) and the [lesson one review](../experiments/context-engineering/reviews/) attached to their original artifacts.

## Reuse beyond the readings

- [Original investigation](../research/context-engineering/) and [six-case replay](../experiments/context-engineering/lesson-02/replay.py) support W2. They show selection, with no inference call. The [rank calculation](../experiments/context-engineering/lesson-02/rank_example.py) is an illustrative extension.
- [Gemini](../experiments/gemini-deep-research/context-engineering/), [DeerFlow](../experiments/deerflow-deep-research/context-engineering/), [Last30Days](../experiments/last30days/context-engineering/) and [Research Atlas](../experiments/research-atlas/context-engineering/) feed one [synthesis](../experiments/knowledge-synthesis/context-engineering/) and [technical explanation](../experiments/context-engineering/). Treat shared sources as one line of evidence. Consult these after selecting the engineering question.
- The [four-lesson plan](../experiments/context-engineering/lesson-plan.md) has two unbuilt proposals. Move continuity into W3 and evidence sufficiency into T3 and I1. Keep the [illustration experiments](../experiments/context-illustration-comparison/), [page designs](../experiments/book-design/) and [artwork](../design/) as production resources. Earlier variations, archived images and handoff records belong to their parent unit.

## What was missing

Before this work **O1, W1, T2, S3, I2 and I3** had no primary reading. The scanner case assigned to O2 also gives W1 a starting point. S2 and F2 still needed an exercised permission boundary and an independent revision check. The new project supplies a local reproduction, two specific wrong fixes, a candidate patch and an independent review. A different AI worker completed the [second request](project/review/#does-the-approach-transfer-to-a-second-change) locally. Hosted automation and a run with human maintainers remain to be demonstrated. A primary mapping is a routing decision, never a completion badge.
