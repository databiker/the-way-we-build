# Can an engineer design the context for repeated work?

[Read Lesson 2](../illustrated-lesson/) · [The brief](../brief.md) · [Sources](../research.md) · [Three recorded reviews](../inputs/) · [Reader transcript](../illustrated-lesson/lesson-reader.md)

## What changed

The old lesson taught a search diagnosis. A later draft required database knowledge. A third opened with an example and delayed the concept. We set those drafts aside. This edition teaches how information reaches a model, what goes into a request, which parts change across work orders, what the harness checks and how to measure repeatability. One short example follows the explanation.

## Independent reviews

| Review | Evidence and change |
| --- | --- |
| Topic and sequence | The commissioning reviewer read the first context lesson and checked what a reader already knows. The new lesson stands alone. A separate editor checked the explanation with the example removed. The editor recommended explaining what happens when the window fills. The revised page teaches the work-order sequence, timing, position, priority, token costs and the effects of unnecessary inputs. |
| Sources | The [claim matrix](claims.csv) links the teaching claims to the source notes. The sources in [research](../research.md) distinguish observed replies from design advice. The validator flags attention as a mechanism for expert review. We checked the Google transformer explanation and scoped the wording to transformers. We have no human expert signoff. |
| Practitioner | The review instruction and opening were identical in all three input files. Changing the brief changed the recorded judgment. We clarified that reviewers saw an opening and illustrative briefs, and kept the original readings separate. One response per condition cannot provide a reliability estimate. |
| Instruction | [Seven objectives](../curriculum/requirements.csv) address designing and checking context. The [earlier search text](../curriculum/baseline.csv) had five partial and two indirect matches. The [current audit](../curriculum/coverage.csv) found direct teaching evidence for all seven. This measures coverage. The separate question on reliability was added after the original assessment and is reported independently. |
| Illustration | The [image-only reader](../illustrated-lesson/work/01/reader.md) followed the marked page from the cabinet and explained what can change between calls. The [critic](../illustrated-lesson/work/01/critique.md) found the small labels hard to read at phone width. The text repeats their meaning. The site keeps zoom and fit controls. |
| Book | The [earlier lesson](../../../experiments/context-illustration-comparison/illustrated-lesson/) treats model knowledge and access. The current page uses the distinction between access and inclusion to explain when a tool result consumes space. The independent curriculum reader verified that the window, order and reliability explanations stand on their own. The [guide on retrieval](../../../guides/guide-to-context-engineering/) covers further detail. The full planned book has yet to be tried with readers. |

## What the reader demonstrated

Separate AI sessions performed the reviews. The [nine expectations](evals.json) and [controls](controls.md) were recorded at [218d455](https://github.com/databiker/the-way-we-build/commit/218d4555624e29aacffb19af27c9ab4f311b1c74). A pilot of the earlier example-led version scored 7/9. The reader left implicit when a tool result entered the input and how to verify the result against the original. The final text explicitly covers both. A new reader saw only the assembled Markdown and its single image before answering any application prompt.

The final [independent grade](grading.json) found evidence for **9 of 9** reserved expectations in the [unaided explanation](../illustrated-lesson/lesson-reader.md) and [application answers](application.md). The reader distinguished a file being discovered from its contents reaching a call. They proposed comparing the first request with the one just before an edit, then changing a single input in a clean run.

In a [separate engineering check](reliability.md), the reader distinguished timing, placement and priority, scoped guidance, isolated work orders and specified checks on the result. They would measure first-pass success for valid orders and correct stops separately. That answer was outside the nine-point assessment.

This is one simulated reader. It supplies evidence of comprehension in this trial. It cannot certify the reliability of a coding agent, its environment or human learning outcomes.
