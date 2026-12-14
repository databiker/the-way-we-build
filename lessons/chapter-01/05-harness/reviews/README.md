# Review · What is a harness?

[Read the illustrated question](../illustrated-lesson/) · [Question 396](https://github.com/databiker/the-way-we-build/issues/396) · [Chapter reading](../../reading.md)

## What changed

**Sources.** The software around the model coordinates both the approach to a call and the handling of its output. The sources support this functional account without revealing private app internals. The independent research review checked the [claim matrix](claims.csv) against the [research](../research.md). Its evidence IDs are listed below.

**Practice and editing.** The reviewer held June/rules.txt constant and varied the starting folder. Inside June the lookup failed. One level up it succeeded. A simulated refusal skipped the call. The text now distinguishes a declined approval from a file error and makes clear who receives the model’s reply. The diagram shows the stop before the read. The practitioner rechecked the revised findings and artwork. The [local exercise](../../evidence/) covers file operations only. It cannot verify a live Copilot session or a particular model’s response.

**Book and illustration.** The book reviewer mapped the [required material](../curriculum/requirements.csv) to [exact passages](../curriculum/coverage.csv). All current objectives have direct evidence. An [image-only reading](../illustrated-lesson/work/01/reader.md) and separate [design review](../illustrated-lesson/work/01/critique.md) informed the [illustration decision](../illustrated-lesson/work/01/accepted.json).

## What a fresh reader demonstrated

The reader traced the tool request and possible return of a name, then stopped the attempt when approval was refused. They left use of the result open.

| Independent AI reading | Checks met |
| --- | --- |
| [Unaided explanation](../illustrated-lesson/lesson-reader.md) | 1/1 |
| [Different task](application.md#application) | 3/3 |
| [Changed fact](application.md#changed-condition) | 2/2 |

The [questions](evals.json) and [controls](controls.md) were [reserved before lesson planning](https://github.com/databiker/the-way-we-build/commit/566919f89c5616538f25a131e015976b88b49800). A reader saw only the assembled section and image first. The other prompts followed individually without feedback. A separate [grader](grading.json) used the corresponding answer for each criterion. Partial evidence counted as a miss. One simulation cannot predict how beginners will respond.

## Evidence IDs

- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **A** · [Session controls](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) · Starting a session, modes, permissions, choosing a model, chats and session history.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **T** · [Local comparison](../../evidence/README.md) · A controlled file lookup, independent of any model.
