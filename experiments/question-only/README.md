# How much guidance does a question need?

Two blind AI editors independently preferred the question-only page in all three pairs for teaching the title question. All three changed the subject’s setting. A question alone gave the illustrator a clear teaching goal, but it left the choice of case study wide open.

For a series about Peli’s Agent Factory, try a question plus one sentence naming the real case and the decision to explain. That middle ground remains untested.

## [#310](https://github.com/databiker/the-way-we-build/issues/310) · How did one issue become an illustrated guide?

| [Detailed brief · K](310/brief.png) | [Question alone · N](310/question.png) |
| --- | --- |
| ![Case history from issue 295 to PR 309](310/brief.png) | ![The guide illustrates its own production and reader test](310/question.png) |
| [Sources and limitations](310/brief.md) | [Sources and limitations](310/question.md) |

**K’s reader** traced a GitHub question to an open PR but emphasized avoiding duplicate CSV rows. The connection to restarting VS Code was unclear.

**N’s reader** explained how research, reference art and a sketch become a draft. They understood that a fresh reader’s takeaway decides whether to redraw. The self-referential example left them looking for an earlier issue.

**Both editors chose N** for the visible feedback loop. K alone documents #295 and #309, the files, checks, timestamps and limits of public evidence. N illustrates a process. It cannot establish which private steps happened in that case.

## [#312](https://github.com/databiker/the-way-we-build/issues/312) · What goes into one agentic workflow?

| [Detailed brief · J](312/brief.png) | [Question alone · M](312/question.png) |
| --- | --- |
| ![GitHub issue triage and separate write job](312/brief.png) | ![A room search adapts after the first room is busy](312/question.png) |
| [Sources and limitations](312/brief.md) | [Sources and limitations](312/question.md) |

**J’s reader** described Markdown, compilation, the read-only agent and the separate job authorized to apply a label. The community label mentioned in the footer was missing from the pictured instructions.

**M’s reader** explained why the agent tried Pine when Oak was busy and why a person still decides whether to book. They could not tell who checked the final answer.

**Both editors chose M** because a result visibly changes the next action. J teaches a different skill. It lets a practitioner inspect Peli’s actual workflow, trace permissions and distinguish GitHub Actions from the ChatGPT producer. Keep J for that chapter and borrow M’s decision point.

## [#324](https://github.com/databiker/the-way-we-build/issues/324) · How do retries repeat a job without repeating its effects?

| [Detailed brief · P](324/brief.png) | [Question alone · L](324/question.png) |
| --- | --- |
| ![A queue worker looks for the original issue before creating another](324/brief.png) | ![Two requests with key K7 return the same ferry seat](324/question.png) |
| [Sources and limitations](324/brief.md) | [Sources and limitations](324/question.md) |

**P’s reader** could recover issue 41 by key B7 and recognized that replay only predicts dispatch. They wondered whether the preview would identify B7 for retry.

**L’s reader** explained why the service returned seat 12 after a lost reply. The agent’s position beside the service ledger made it seem able to see the successful booking.

**Both editors chose L** for following one key through an uncertain outcome. The ferry service records the key and booking together. P’s lookup example assumes one worker at a time. It also covers the GitHub replay distinction that L omits. P has a masthead typo inherited from the previous trial.

## How the comparison worked

- Reused the three [previous short-README exports](https://github.com/databiker/the-way-we-build/tree/b1f798be21055f97813a943ab55eb0b5c5ae31d7/experiments/readme-349) byte for byte. All six pages used the [same 318-word README](../../README.md), visual guidance, [workshop](../../design/places/workshop.png) and [Anatomy of an Agent](../../design/references/anatomy-of-an-agent.webp).
- Three fresh producers received only the title question as subject guidance. They could research external primary sources. They could not consult this project’s issues, history or prior guides. This also limited discovery of the historical case in #310.
- Six fresh AI readers each saw one randomly lettered 1122 × 1402 export and explained what happened, what they learned and what confused them. The summaries above paraphrase their answers.
- Two additional AI editors saw the pairs in reverse orders with the title questions only. Neither saw the input assignments or issue bodies. The images themselves contain clues about specificity. The separate assessment against the full issues was unblinded.
- One first pass per condition, no redraws. Agreement here does not establish how often the result would repeat or how human readers would vote. None of these trial images replaces a published guide.
