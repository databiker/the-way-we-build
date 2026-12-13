# What a search hit establishes

[Chapter question](../question.md) · [Shared synthesis](../../knowledge-synthesis/context-engineering/README.md) · [Source experiment](../../../research/context-engineering/README.md#local-test)

Lesson two follows the exception in the chapter’s active-user example. The investigation reused the chapter research and reopened the following evidence on 13 December 2026.

- [Microsoft's example index](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections) stores a title and parent ID on each passage. Matching the title cannot distinguish neighboring passages. [Layout-based splitting](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking) is one way to preserve source structure.
- In [LangSmith's Python example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial#generate-answers), the application returns retrieved objects and joins their page text for the prompt. What appears in the search record and what goes into a model request can differ. The example does not use the word limit below.
- The [SQLite FTS5 documentation](https://www.sqlite.org/fts5.html) describes ranked full-text matches. The [local replay](replay.py) uses two five-word passages, orders tied matches by ID and includes whole passages while they fit. Run it with Python 3 and SQLite FTS5.

| Query | Max hits | Words available | Returned | Included |
| --- | ---: | ---: | --- | --- |
| active | 1 | 10 | D | D |
| active | 2 | 5 | D, E | D |
| active | 2 | 10 | D, E | D, E |
| active | 1 | 20 | D | D |
| active | 3 | 5 | D, E | D |
| test | 1 | 10 | E | E |

D is the definition. E is the exception. The first two selected strings are byte-for-byte identical. The fourth and fifth runs test the tempting repair at the wrong step. The last run recovers the exception alone. This explains why retrieving more matches, allocating more space and changing the query are different interventions.

These are selected text strings in a small simulation. It tests neither a provider nor a model. The suggested design of keeping a rule with its exceptions is an inference to test against the operator’s own documents. The question of what survives future calls belongs to lesson three.
