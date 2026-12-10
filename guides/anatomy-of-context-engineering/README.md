# Anatomy of Context Engineering

A search can find the right page and the model can still miss the answer. Follow the gold flower from the filing cabinet to the green desk. At what point can the model read the passage?

![Anatomy of Context Engineering. Six inputs share a desk with room for output. A gold flower marks the passage as it moves from an index through search and reranking into the request. A tool result or a shorter history changes what fits next time.](anatomy-of-context-engineering.png)

## How the system rebuilds context

![A document becomes searchable passages. Retrieval and memory feed a shared token budget. The model can answer or request a tool, and selected results feed the next call.](anatomy-of-context-engineering-architecture.png)

Read the drawing from the cabinet to the desk. The cabinet persists across calls. The desk shows one call. The software can rebuild the desk many times without rebuilding the cabinet.

In this design, each section keeps its source and access rules. The keyword index uses its words. The vector index uses an embedding, a list of numbers that represents meaning. Hybrid search combines both sets of matches. A query plan guides the search. The selected text supplies the evidence.

A second desk is optional. A subagent can explore many documents in its own context and send back a short finding with citations. That saves space on the first desk but gives the handoff a chance to lose a qualification. Keep the source link so the receiving agent can check the original wording.

## What gets a place on the desk?

The **context window** is the desk’s capacity. **Context** is what’s on it for this call. The **harness** is the software around the model that assembles the request, handles tool calls and decides what to carry forward. Context engineering means designing those choices.

The instructions and the current task tell the model what to do. Selected history preserves decisions. Tool definitions tell it what it can ask for. A tool result tells it what actually happened. A file path gives the model a way to ask for a page. Only when the text reaches the desk can the model read that passage.

All six inputs compete for space. The ruler shows a shared token budget, with room left for the response. The split is illustrative. If a tool returns a thousand lines, keeping the relevant lines and a link to the full result can preserve an earlier constraint that would otherwise fall off the desk.

## How the page gets there

**Load it up front** when a short rule applies to every request. This makes the rule consistently available and costs space on every call.

**Retrieve it by relevance** when the useful passage depends on the question. The illustration shows one implementation of retrieval-augmented generation (RAG). Before a question arrives, an indexer splits documents into passages and records where each came from. At query time, keyword search can catch an exact identifier while vector search can find a paraphrase. An optional reranker compares candidates against the question. The harness selects passages that fit and supplies them with their sources. The model then generates an answer using that evidence.

**Fetch it on demand** when the next useful detail depends on an earlier result. The model can request a file read or a search. The harness checks access, runs the permitted operation and returns the result on a later call. This costs another round trip but lets the model narrow the search. A search tool can itself use RAG.

## What survives the next call?

A summary saves space by losing detail. Keep exact constraints, unresolved questions and source references when shortening history. A saved note can outlive the conversation, but it only helps a later call if the system brings it back.

## Where did the answer go wrong?

Compare the search results with the **actual input to the call that produced the answer**. A search log alone can’t tell you what the model saw.

| What you find | What to check next |
| --- | --- |
| The passage never appeared in search. | Check access, index freshness and whether the query matched the wording. |
| Search found it, but the request left it out. | Inspect reranking, duplicate removal and the space left after tool results. |
| The request included the rule but omitted its exception. | Check the passage boundary and any summary. Fetch the adjacent text. |
| The complete passage reached the model. | Check for conflicting versions and ask the model to point to the evidence behind its answer. |

## Further reading

- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) covers loading information on demand, compaction and persistent notes.
- Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) explains how passages lose context when split and how hybrid search and reranking work.
- OpenAI, [Function calling](https://developers.openai.com/api/docs/guides/function-calling) walks through the handoff from model request to application execution and returned output.

- Microsoft, [Retrieval-augmented generation in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) compares single-query retrieval with planning multiple searches.
