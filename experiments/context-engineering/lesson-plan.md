# Why did the assistant miss a change?

[Question](question.md) → [Research and sources](../knowledge-synthesis/context-engineering/README.md#sources-and-limits) → [Synthesis](../knowledge-synthesis/context-engineering/README.md) → [Full explanation](README.md)

Start with someone who has used an assistant but has never inspected a model call. Build toward diagnosing an incorrect answer from evidence. The sequence follows what the reader needs to know before they can make the next distinction.

| Lesson | What the reader should understand | Evidence and transfer question | State |
| --- | --- | --- | --- |
| 1. What does a language model know right now? | Training supplies general capabilities. The application supplies the changing facts for each call. Access, inclusion and use can fail separately. | Explanation §§1–2 and [position study](https://aclanthology.org/2024.tacl-1.9/). A support bot quotes an expired return policy. What would you inspect before blaming memory? | [Existing illustrated lesson](../context-illustration-comparison/illustrated-lesson/README.md) |
| 2. How can a search find the right document and lose the rule? | Follow a qualification from a versioned source through extraction, indexing, word and vector retrieval, rank fusion, reranking and request assembly. | §§3–4 and [reproduced example](../../research/context-engineering/README.md). Use a new question to explain which passages can enter the shortlist, why some disappear and which repair would preserve the rule and its qualification. [Coverage and exclusions](lesson-02/curriculum/) | [Illustrated lesson](lesson-02/illustrated-lesson/) |
| 3. What survives the next call? | Follow a rule through a summary, a saved note and a source revision. A current source can coexist with a stale note. | §§5–7 and [synthesis](../knowledge-synthesis/context-engineering/README.md#what-should-survive-when-history-shrinks). A limit changed yesterday. What would establish which version applied? | Planned |
| 4. How can you tell whether the evidence was enough? | Combine the earlier distinctions. Compare search coverage, the exact input and responses when one rule changes. | §8 and [coverage findings](../knowledge-synthesis/context-engineering/README.md#how-much-evidence-is-enough). A search examined 100 of 230 items. What conclusion is justified by zero matches? Then give the reader a partial record from a different task. Ask where the exception was last visible, what evidence is missing and how varying just the exception could test its influence. | Planned |

## Check the first lesson

The [first reader](https://github.com/databiker/the-way-we-build/blob/a52e7114055657172fdd53b20bc6b79e68ebda09/experiments/context-illustration-comparison/illustrated-lesson/lesson-reader.md) explained the booking example. That reading left the return-policy question open. The [follow-up review](reviews/) checks the revised lesson against the same goal in another setting.

Keep catalog coverage and summary design out of lesson one. Readers need to understand a single call before tracing loss across multiple calls. A detailed permissions tutorial is outside this chapter.

## What was reused

The original integration combined four reports and an architecture investigation. The new lesson review reuses the three approved illustrations. Lesson two first explains how candidates are found and ranked. The repair experiment then isolates two later losses. Lessons three and four still need production. A full chapter reading remains open.
