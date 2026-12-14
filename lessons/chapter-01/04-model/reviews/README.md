# Review · What is a model?

[Read the illustrated question](../illustrated-lesson/) · [Question 434](https://github.com/databiker/the-way-we-build/issues/434) · [Chapter reading](../../reading.md)

## What changed

**Sources.** The provider of a model and the service offering access can differ. A picker can express a request. Identifying a particular serving model needs separate evidence. The independent research review checked the [claim matrix](claims.csv) against the [research](../research.md). Its evidence IDs are listed below.

**Practice and editing.** Adding a rule supplied a checkable answer without changing the question. No model inference was run. The edit adds the possible answer in words. The caption explains that the diagram compares two inputs, since its fork could also suggest outputs. The documentation now uses only mapped sources. The practitioner rechecked the revised findings and artwork. The [local exercise](../../evidence/) covers file operations only. It cannot verify a live Copilot session or a particular model’s response.

**Book and illustration.** The book reviewer mapped the [required material](../curriculum/requirements.csv) to [exact passages](../curriculum/coverage.csv). All current objectives have direct evidence. An [image-only reading](../illustrated-lesson/work/01/reader.md) and separate [design review](../illustrated-lesson/work/01/critique.md) informed the [illustration decision](../illustrated-lesson/work/01/accepted.json).

## What a fresh reader demonstrated

The reader sought a missing rule before relying on a deadline and rejected the same deadline when it contradicted supplied text. They identified what Auto left open.

| Independent AI reading | Checks met |
| --- | --- |
| [Unaided explanation](../illustrated-lesson/lesson-reader.md) | 1/1 |
| [Different task](application.md#application) | 3/3 |
| [Changed fact](application.md#changed-condition) | 2/2 |

The [questions](evals.json) and [controls](controls.md) were [reserved before lesson planning](https://github.com/databiker/the-way-we-build/commit/566919f89c5616538f25a131e015976b88b49800). A reader saw only the assembled section and image first. The other prompts followed individually without feedback. A separate [grader](grading.json) used the corresponding answer for each criterion. Partial evidence counted as a miss. One simulation cannot predict how beginners will respond.

## Evidence IDs

- **I** · [Google’s introduction to language models](https://developers.google.com/machine-learning/crash-course/llm/transformers) · Learned patterns and prediction in units of text.
- **G** · [Models in Copilot](https://docs.github.com/en/copilot/concepts/models/overview) · Named, automatic and Fusion selections.
- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **K** · [Managing context](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) · Available information for a response and the limits of retained conversation.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **H** · [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) · Access by plan and policy.
- **T** · [Local comparison](../../evidence/README.md) · A controlled file lookup, independent of any model.
