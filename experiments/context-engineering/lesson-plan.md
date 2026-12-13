# Why did the assistant miss a change?

[Question](question.md) → [Research and sources](../knowledge-synthesis/context-engineering/README.md#sources-and-limits) → [Synthesis](../knowledge-synthesis/context-engineering/README.md) → [Full explanation](README.md)

Start with someone who has used an assistant but has never inspected a model call. Build toward diagnosing an incorrect answer from evidence. The sequence follows what the reader needs to know before they can make the next distinction.

| Lesson | What the reader should understand | Evidence and transfer question | State |
| --- | --- | --- | --- |
| 1. What does a language model know right now? | Training supplies general capabilities. The application supplies the changing facts for each call. Access, inclusion and use can fail separately. | Explanation §§1–2 and [position study](https://aclanthology.org/2024.tacl-1.9/). A support bot quotes an expired return policy. What would you inspect before blaming memory? | [Existing illustrated lesson](../context-illustration-comparison/illustrated-lesson/README.md) |
| 2. How can a search find the right document and lose the rule? | Once the reader understands a call, follow one exception from source to search result to assembled input. | §§3–4 and [reproduced example](../../research/context-engineering/README.md). If a search returns the exception but the model never sees it, which step should you examine? | Planned |
| 3. What survives the next call? | Follow a rule through a summary, a saved note and a source revision. A current source can coexist with a stale note. | §§5–7 and [synthesis](../knowledge-synthesis/context-engineering/README.md#what-should-survive-when-history-shrinks). A limit changed yesterday. What would establish which version applied? | Planned |
| 4. How can you tell whether the evidence was enough? | Combine the earlier distinctions. Compare search coverage, the exact input and responses when one rule changes. | §8 and [coverage findings](../knowledge-synthesis/context-engineering/README.md#how-much-evidence-is-enough). A search examined 100 of 230 items. What conclusion is justified by zero matches? | Planned |

## Check the first lesson

The [existing reader](../context-illustration-comparison/illustrated-lesson/lesson-reader.md) distinguished access, inclusion and use and explained why the booking limit must reach the relevant call. The caption resolved ambiguity about tool availability. The reader did not attempt the return-policy question. A satisfactory answer would check which revision the system could retrieve, what the specific call received and whether the response followed it.

Keep catalog coverage and summary design out of lesson one. Readers need to understand a single call before tracing loss across multiple calls. A detailed permissions tutorial is outside this chapter.

## What was reused

The earlier Documentation Writer trial used the architecture research alone. This revision adds the four-report synthesis to that explanation. The plan maps an existing lesson to the revised document after the fact. The saved review covers lesson one only. No new research services or reader trials ran during this integration.
