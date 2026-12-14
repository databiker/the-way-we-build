# Can the reader choose the right fix?

[Illustrated lesson](../illustrated-lesson/) · [Original goal](../../question.md) · [Lesson plan](../../lesson-plan.md) · [Methods and licenses](../../../../.github/skills/create-lesson/references/)

[Compare coverage](../curriculum/) · [Earlier review](https://github.com/databiker/the-way-we-build/tree/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/reviews)

The reviewers and readers were AI agents. Each reader saw one version with its artwork, then answered the same reserved questions in sequence. This comparison has one reader per version. It cannot establish how often real people will succeed or isolate the effect of the illustration.

## Source review

The research reviewer used the K-Dense appraisal and [claim matrix](claims.csv). Fourteen scoped claims passed the evidence review. The reviewer reproduced both scripts, then reversed the tie-break. Both constrained runs kept the exception instead. The order in this example is deliberate. Search has no demonstrated preference for a definition.

The reviewer caught a loose use of “inputs.” The [evidence note](../evidence.md) now identifies the first two selected strings as identical. The updated review matched the six SQLite cases, checked the ranking calculation separately and distinguished a known match from a hypothetical embedding result. Recovering a neighboring passage remains a proposed fix to test.

| ID | What the reviewer checked |
| --- | --- |
| AZ | [Index projections](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections), consolidated index and `/document/pages/*` selector. [Layout](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking), headings and section-level splitting. |
| LC | [LangChain semantic search](https://docs.langchain.com/oss/python/langchain/knowledge-base), document splitting, source metadata and a one-result similarity search over PDF chunks. |
| LS | [LangSmith’s Python example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial#generate-answers), where the application joins page text for a prompt and returns the documents separately. It does not use the word allowance in our example. |
| SQL | [FTS5 sorting](https://www.sqlite.org/fts5.html#sorting_by_auxiliary_function_results) and [SELECT ordering and limits](https://sqlite.org/lang_select.html#orderby). |
| RUN | [Original experiment](../../../../research/context-engineering/README.md#local-test) and [six-case replay](../replay.py). The inputs are two separate synthetic passages. Neither experiment runs a model. |
| LAYOUT | [Layout and text splitting](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking), extracting passages from sections. |
| FT | [How terms are indexed](https://learn.microsoft.com/en-us/azure/search/search-lucene-query-architecture), stage three. |
| VEC | [Vector similarity](https://learn.microsoft.com/en-us/azure/search/vector-search-overview), indexed and query vectors. |
| HYB | [Hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview), text and vector retrieval. |
| RRF | [Rank fusion](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking), positions in each list. [Reproduce the calculation](../rank_example.py). |
| SEM | [Semantic ranking](https://learn.microsoft.com/en-us/azure/search/semantic-search-overview), inputs to a second pass. A query rewrite that fetches new candidates is a separate operation. |
| SYNC | [Indexer schedules](https://learn.microsoft.com/en-us/azure/search/search-howto-schedule-indexers), delays between a change and a new index. |
| ACL | [Document-level access](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview), eligibility for a particular user. |

## Curriculum and sequence

The independent book reviewer used the full explanation, then checked the reading order, first illustrated lesson and five neighboring guides covering context, file reading, embeddings, the anatomy of context engineering and the guide to context engineering. The first lesson already compared identical outgoing excerpts. This time the reader traces the missing footnote *before* the search returns. The [coverage review](../curriculum/) accounts for all 22 source outcomes, including the five assigned elsewhere or excluded with reasons.

## Technical and editorial review

The practitioner used sections 2 and 6 of GitHub’s Technical Content Evaluator and reran both scripts. Nine words still leave the second five-word passage out. With equal weights and offset 60, the two second places give Rule a score of 1/31. The single first places each give 1/61. Removing just the second item in the word list leaves Help and Exception tied for first instead. We explicitly distinguish the illustrative ranks from measured SQLite hits and specify any-word matching. The practitioner confirmed these edits. None of these runs measures a model’s response.

The editor read the draft before the question and design plan. Using sections 5 and 9 and the detailed editorial pass, they questioned the assumption that a wrong answer proves the exception was missing. The opening now asks what reached the model. Both search methods look for the same exception. The ending asks for the missing record and acknowledges other causes. The editor rechecked all three changes. We also made the opening footnote consistent throughout.

## Illustrations

The [folder](../illustrated-lesson/work/01/) and [two repairs](../illustrated-lesson/work/02/) retain their original approvals, prompts and image-only readings. Their briefs and pixels are unchanged. The new figure sits between them in the reading order.

A reader given [the ranking picture](../illustrated-lesson/03-two-searches.png) alone [explained why two second places won](../illustrated-lesson/work/03/reader.md) and why the reranker could no longer consider either search’s first choice. The [visual reviewer](../illustrated-lesson/work/03/critique.md) found the two rows and the cutoff readable at 350 pixels, including in grayscale. The desk could suggest the final model request. The caption and alternative text name the reranker as the recipient. The practitioner checked the three paintings against the worked example and replay. The assembled lesson orders them by what happens to the footnote, with the new diagram between the folder and the two repairs.

## Reading both lessons

The book reviewer walked through both assembled lessons and all six figures. Lesson one’s two booking requests contain the same heading. In lesson two the reader can now ask for the returned records and distinguish the two causes. The order of the three new lesson figures and the middle caption passed. The ending returns to the missing footnote without claiming the model used it. The reviewer suggested introducing the name “rank fusion” in prose as well. The illustration currently names the operation after the text explains how it works. This trial ends with the handoff to summaries. Lessons three and four are still planned.

## Can the reader apply the lesson?

The [reserved questions](evals.json) moved from the active-user example to a gallery that permits photography but forbids flash. The live log then changed. The sorter’s second input was a closing time, so increasing its return limit could no longer recover the restriction. Each reader answered unaided before seeing the gallery case, then received the correction without feedback.

| Same criteria for both readings | Earlier reader | Revised reader |
| --- | ---: | ---: |
| Explain the lesson unaided | 2/2 | 2/2 |
| Diagnose the gallery incident | 8/10 | 8/10 |
| Reconsider after the corrected log | 2/5 | 3/5 |
| **Total** | **12/17** | **13/17** |

[Earlier reading](../curriculum/control/lesson-reader.md) · [Earlier incident note](../curriculum/control/application.md) · [Earlier grades](../curriculum/control/grading.json) · [Revised reading](../illustrated-lesson/lesson-reader.md) · [Revised incident note](application.md) · [Revised grades](grading.json)

The revised reader explained how the combined ranking lost the footnote before seeing the gallery case. On the new task they described comparing numerical representations for “strobe” and “flash.” They also checked access and looked for the extracted text between source and index. The earlier reader missed these three actions. Both withdrew the live limit fix once the log changed. The revised reader proposed using the location on the surviving card to recover the next line of the same authorized edition.

Four partial answers remain failed under the original key. Two were common to both readers, and two had passed in the earlier reading.

| Outcome | What remains unproven | Decision |
| --- | --- | --- |
| R04 · Both | Both explained the cost of a larger passage. Neither explained the extra precision of a short match in the gallery case. | This is the strongest teaching gap. The draft explains the trade-off once. Try having a future reader compare the exact matches produced by two different passage boundaries. |
| R10 · Both | Both knew the sorter could never recover the missing restriction. Neither explicitly proposed moving closing time ahead of the photography permission. | Both graders questioned this requirement. A better relevance sort has little reason to favor closing time. A future test should separate what order is possible from what would help. |
| R15 · Revised | The reader located the flash restriction and recognized the missing identifier. They left implicit why searching only for “flash” discards the permission. | Ask the next reader to name the retained and lost lines and the words responsible. |
| R17 · Revised | The reader identified the first verified absence at the sorter and requested the earlier lists. They did not explicitly name the source guide as the last confirmed occurrence. | Ask for both boundaries of the gap. Keep the source distinct from what the live service could read. |

We retained all four misses. The [coverage audit](../curriculum/) shows where the relevant teaching occurs. This run supports review of the expanded lesson. A single pair of simulated readings with separate graders gives little evidence about the size or reliability of a learning gain. The most useful next trial would vary passage boundaries and separate possible from useful reorderings before any further rewriting. Changes to the questions require a new reservation and fresh readers.
