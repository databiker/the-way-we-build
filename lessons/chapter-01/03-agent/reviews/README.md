# Review · What is a coding agent?

[Read the illustrated question](../illustrated-lesson/) · [Question 394](https://github.com/databiker/the-way-we-build/issues/394) · [Chapter reading](../../reading.md)

## What changed

This page now hands the proposed retry directly to the question about the harness. The book reviewer checked coverage again. The practitioner checked the transition and a fresh reader completed the original prompts with a separate grader. The illustration and its reviews are unchanged. [Previous trial](https://github.com/databiker/the-way-we-build/tree/a53776e28e0f4952536661adbc626bc4d1a9381e/lessons/chapter-01/03-agent/reviews/)

**Sources.** The account separates actual file reads from a possible choice an agent could make after an error. Access to one tool cannot establish access to another. The independent research review checked the [claim matrix](claims.csv) against the [research](../research.md). Its evidence IDs are listed below.

**Practice and editing.** Removing the s gave a missing file and adding it back produced the shipping rule. The book review asked for editing capability and approval to be explicit. The first two earlier chapter trials also put the starting folder in question. The revised text introduces the parent folder before the diagram. The earlier chapter reader still looked back but correctly explained when to use the shorter name. The practitioner rechecked the revised findings and artwork. The [local exercise](../../evidence/) covers file operations only. It cannot verify a live Copilot session or a particular model’s response.

**Book and illustration.** The book reviewer mapped the [required material](../curriculum/requirements.csv) to [exact passages](../curriculum/coverage.csv). All current objectives have direct evidence. An [image-only reading](../illustrated-lesson/work/01/reader.md) and separate [design review](../illustrated-lesson/work/01/critique.md) informed the [illustration decision](../illustrated-lesson/work/01/accepted.json).

## What a fresh reader demonstrated

The reader used a failed read to guide a search, changed course after a successful read and required an editing tool, permission and a saved comparison.

| Independent AI reading | Checks met |
| --- | --- |
| [Unaided explanation](../illustrated-lesson/lesson-reader.md) | 2/2 |
| [Different task](application.md#application) | 2/2 |
| [Changed fact](application.md#changed-condition) | 2/2 |

The [questions](evals.json) and [controls](controls.md) were [reserved before lesson planning](https://github.com/databiker/the-way-we-build/commit/566919f89c5616538f25a131e015976b88b49800). A reader saw only the assembled section and image first. The other prompts followed individually without feedback. A separate [grader](grading.json) used the corresponding answer for each criterion. Partial evidence counted as a miss. One simulation cannot predict how beginners will respond.

## Evidence IDs

- **A** · [Session controls](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) · Starting a session, modes, permissions, choosing a model, chats and session history.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **T** · [Local comparison](../../evidence/README.md) · A controlled file lookup, independent of any model.
