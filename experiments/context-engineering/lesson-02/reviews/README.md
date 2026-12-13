# Can the reader choose the right fix?

[Illustrated lesson](../illustrated-lesson/) · [Original goal](../../question.md) · [Lesson plan](../../lesson-plan.md) · [Methods and licenses](../../../../.github/skills/create-lesson/references/)

These are independent AI reviews. A single simulated reader can expose a gap or demonstrate a particular answer. It cannot establish how often real readers will succeed.

## Source review

The research reviewer used the K-Dense appraisal and [claim matrix](claims.csv). Seven claims had direct support within the stated limits. The reviewer reproduced both scripts, then reversed the tie-break. Both constrained runs kept the exception instead. The order in this example is deliberate. Search has no demonstrated preference for a definition.

The reviewer caught a loose use of “inputs.” The [evidence note](../evidence.md) now identifies the first two selected strings as identical. The final check matched all six cases. Recovering a neighboring passage remains a proposed fix to test.

| ID | What the reviewer checked |
| --- | --- |
| AZ | [Index projections](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections), consolidated index and `/document/pages/*` selector. [Layout](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking), headings and section-level splitting. |
| LC | [LangChain semantic search](https://docs.langchain.com/oss/python/langchain/knowledge-base), document splitting, source metadata and a one-result similarity search over PDF chunks. |
| LS | [LangSmith’s Python example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial#generate-answers), where the application joins page text for a prompt and returns the documents separately. It does not use the word allowance in our example. |
| SQL | [FTS5 sorting](https://www.sqlite.org/fts5.html#sorting_by_auxiliary_function_results) and [SELECT ordering and limits](https://sqlite.org/lang_select.html#orderby). |
| RUN | [Original experiment](../../../../research/context-engineering/README.md#local-test) and [six-case replay](../replay.py). The inputs are two separate synthetic passages. Neither experiment runs a model. |

## Technical and editorial review

The practitioner applied sections 2 and 6 of GitHub’s Technical Content Evaluator. They predicted that nine words in B would still drop the five-word exception. The trace showed both passages returned and only the definition kept. Ten words kept both. The draft now says the app checks each whole passage in order and keeps it if it fits. That distinction matters when a later passage is shorter.

A separate editor read the draft before seeing the goal, then used sections 5 and 9 and the detailed editorial pass. Hiding the final column obscured the puzzle. Both identical results now stay visible, side by side. The editor confirmed the revision separates what the script selected from what an actual app would send. The proposed follow-up changes one sentence and holds the rest of the request fixed.

## Reading order

At planning, the book reviewer checked the chapter plan, first lesson and neighboring coverage of context, reading files, embeddings, the two Anatomy of Context guides and the two context engineering guides. Lesson one already explains where information can disappear. Lesson two now asks the reader to choose one repair, predict its effect and verify both sentences. It reserves summaries and persistence for lesson three.

## Illustration checks

Two separate image-only readers saw the original PNGs with neutral filenames. Each design critic saw the corresponding brief, original workshop assets and image. The visual planning and critique used [Infographic Design](https://github.com/databiker/the-way-we-build/blob/55d8e12009cf22bb9752f81caa4bfba718f5ed48/.github/skills/infographic-design/SKILL.md) and [Anthropic’s Design Critique](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/design-critique).

- [The folder](../illustrated-lesson/work/01/reader.md) conveyed that the rule reached the desk without its exception. The [critic](../illustrated-lesson/work/01/critique.md) could read all three labels at 350 px. The picture leaves the cause open for the next experiment.
- [The two fixes](../illustrated-lesson/work/02/reader.md) prompted the correct intervention in both runs. The [first critic](../illustrated-lesson/work/02/v1/critique.md) spotted a difference in the drawn size of the two passages. It could suggest that the exception used more words. Both have five. The [first image](../illustrated-lesson/work/02/v1/) and reading remain available for comparison.

The practitioner rechecked the wording and both PNGs. The quantities match the trace. The brace connects alternatives to their shared result. The caption explicitly links “Rule” in the diagram to “Definition” in the table.

The artist made the slips equal in size. A new reader again chose both fixes correctly. A [second critic](../illustrated-lesson/work/02/critique.md) could read both labels at 350 px and asked for the requested counts to be clear as well as the returned counts. The caption now gives both limits. The practitioner confirmed the revised quantities and placement.

## Transition from the first lesson

The book reviewer used the booking example from lesson one, then predicted the two repairs before looking at the second figure. They ran the linked replay. Both right changes preserved the pair, both wrong changes failed, and searching for “test” retained only the exception. This tests the transition between the first two lessons. Lessons three and four and the full chapter reading are still open.

## Can the reader use it elsewhere?

An assessor [reserved three prompts](evals.json) and tested [two constructed controls](controls.md) before the draft. The assessor worked separately from the writer and reader. A fresh reader saw only the assembled Markdown and its two illustrations with neutral filenames. We recorded [their explanation](../illustrated-lesson/lesson-reader.md) before sending the next prompt. The same reader answered [two print-shop questions](application.md) in sequence without feedback. The assessor then graded each phase against its own expectations.

| What changed | Where the reader looked | What they would verify |
| --- | --- | --- |
| Two identical excerpts from the active-user definition | Search for A, the app’s evidence allowance for B | Both the definition and exception survive. |
| The five-day foil footnote is in the search result but absent from the request | How the app copies the note field | The request includes two days for standard orders and five for foil. The answer itself is still unknown. |
| The same search result has an empty note | How the footnote gets from the guide into search | The five-day condition reappears before sorting. Reordering the two incomplete records cannot recover it. |

The [independent grading](grading.json) found evidence for **11 of 11 expectations**. The reader located both causes unaided and changed their diagnosis when the note disappeared. They also recognized that seeing both timings in the input cannot establish whether the answer uses them correctly. That is an immediate result from a single AI reader. We did not test retention, a human audience or a production assistant.
