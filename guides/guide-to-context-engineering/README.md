# Guide to Context Engineering

Search can find the right page and the model can still miss the answer. Follow the gold flower from a source file to the green desk. At each step, ask what survived the trip.

![A library prepares keyword and vector indexes. Both searches feed a reranker. The harness combines selected evidence with instructions, history, tool definitions and live results. The model can answer or request another tool call.](guide-to-context-engineering.png)

**Context engineering** is designing what the model sees on each call and how that changes as work progresses. **Retrieval-augmented generation (RAG)** uses information fetched from outside the model to help it generate an answer. In the illustration, RAG spans the search, the inclusion of selected passages in the request and the model’s use of them at the desk.

## 1. Prepare the library

In this design, an indexing process splits documents into passages before anyone asks a question. Each passage keeps a link to its source, its section and the information needed to enforce access rules. A keyword index records terms. An embedding model turns each passage into a list of numbers, called a vector, so search can compare passages by meaning.

Where you cut matters. If a paragraph describes a rule and the next one gives an exception, indexing them separately can make the rule easier to find and harder to interpret. One option is to search short passages, then fetch the surrounding section for the strongest matches.

## 2. Retrieve evidence

Keyword search is useful for an exact identifier. Vector search can connect a question to different wording. Hybrid search combines the two ranked lists. A reranker can then compare the leading passages against the question more closely. Enforce access restrictions when retrieving content, including any surrounding text.

**Who decides when to look?** A short standing instruction can go straight into every request. An application can search before the first model call when the question already identifies the subject. When the first result determines the next question, the model can request further searches through the tool loop. A known file path may need only a direct read. The two indexes in the picture are one design choice.

## 3. Assemble one model call

The **harness** is the software running the agent. Search ranks passages against a query. The harness has a wider decision to make. How much of the model’s limited context window should go to those passages once the task, instructions, conversation, tool descriptions and live results are included?

Three highly ranked passages might repeat the same rule. Keeping one could free enough room for a lower-ranked exception. The blue and gold bar illustrates a trade-off. Its proportions are illustrative, and output limits vary by model.

Follow the bottom arrows from right to left. The model can request a tool. The harness checks and runs the request, then assembles a new call with the result. A tool description tells the model what it can ask for. Only the returned evidence tells it what the tool found.

## 4. Decide what has to survive

| Technique | What crosses into the next request | What to check |
| --- | --- | --- |
| Compact older turns | A summary plus recent messages | Did an exception or unresolved question disappear? |
| Save and retrieve | Selected notes read back from storage | Can the agent find the note, and is it still current? |
| Isolate a subtask | A report from a separate model context | Can the recipient verify the conclusion against its sources? |

These choices work together. A research subagent can return a short finding with source locations. The main agent can save the finding, summarize the discussion and reopen the original before making a decision.

## Find the first place the meaning changed

Suppose a search returns “Retry failed requests.” The next line says “Never retry access denials.” Ask whether an access denial should be retried. That question tests the exception directly.

Compare the source, raw search result, selected excerpt and actual model request. If search missed the second line, widen retrieval. If a filter removed it, return the surrounding paragraph. If a summary lost it, preserve the exact exception. If both lines reached the model, test whether it applies the exception correctly before changing retrieval.

## Further reading

- Anthropic’s [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) explores up-front and on-demand retrieval, compaction, notes and separate contexts.
- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp) illustrates how code can filter tool output before it reaches the model.
- [Advanced tool use](https://www.anthropic.com/research/advanced-tool-use) shows how the tool definitions themselves can be retrieved on demand.
- Lewis and colleagues’ [original RAG paper](https://arxiv.org/abs/2005.11401) explains how retrieval and generation work together.
- [Azure AI Search’s RAG overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) compares classic retrieval with model-directed query planning.
- Anthropic’s [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) explores preserving document context when indexing passages and reranking results.
