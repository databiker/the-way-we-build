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

## Extending the trace upstream

The chapter’s [search architecture](../README.md#3-the-architecture-of-context-engineering) explains how passages become candidates. The follow-up audit reopened these implementation examples.

- [Layout and text splitting](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking) and [passage locations](https://docs.langchain.com/oss/python/langchain/knowledge-base) illustrate how extraction, boundaries, source and offsets affect what can be recovered.
- [Full-text query processing](https://learn.microsoft.com/en-us/azure/search/search-lucene-query-architecture) maps terms to matching records. [Vector search](https://learn.microsoft.com/en-us/azure/search/vector-search-overview) can find related passages with different wording.
- [Hybrid retrieval](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) can run these searches together. [Rank fusion](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) combines their ranked lists. [Second-pass ranking](https://learn.microsoft.com/en-us/azure/search/semantic-search-overview) can reorder candidates. A rewritten query that retrieves new candidates is a separate operation.

The hypothetical ranks in the illustrated walkthrough demonstrate a possible mechanism. We did not measure vector hits. The six-case SQLite replay below the walkthrough tests word matches and text selection only. The source labels, record IDs, product versions and dates in the story are illustrative.

The [rank calculation](rank_example.py) uses two invented lists with equal weights and an offset of 60. The rule appears second twice, which gives it 2/62. Each single first-place result gets 1/61. Removing the meaning list leaves only Help and Rule. The script checks both outcomes using exact fractions. These are ranking credits, not probabilities.

Check access and revision separately. In systems with a [scheduled indexer](https://learn.microsoft.com/en-us/azure/search/search-howto-schedule-indexers), a source update can precede the next search update. [Document-level access](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview) can affect eligibility at query time. Neither cause follows from an empty result alone.
