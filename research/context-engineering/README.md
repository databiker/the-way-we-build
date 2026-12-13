# What is the architecture of context engineering?

Research record for [#379](https://github.com/databiker/the-way-we-build/issues/379) · 13 December 2026

**How does an AI system decide what the model gets to see on each call, and what happens to everything else?**

A system can retrieve the right document and still give the model the wrong evidence. It can also keep a complete conversation in storage while the model receives only part of it. The useful unit of investigation is **one claim, with its qualifications, at one model call**. A document ID, a count of tokens or a successful search cannot establish that a particular exception reached the model.

Two implementations expose different breaks in the chain. In [LangSmith’s Python example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial), the application keeps the retrieved document objects but puts only their text into the request. In [Claude’s optional server-side context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing), a client can submit a complete tool history and the service can replace earlier results with placeholders before inference. An investigator who inspects only returned documents will miss the first break. One who inspects only outgoing requests will miss the second.

This record separates **documented behavior**, **published experimental findings**, **local observations** and **proposed diagnostics**. The two system traces apply documented behavior to a common hypothetical case. The [local test](#local-test) ran against SQLite. No hosted model or production application was run.

## Scope and competing definitions

| Perspective | What it includes | Consequence for investigation |
| --- | --- | --- |
| [Mei et al., A Survey of Context Engineering](https://arxiv.org/abs/2507.13334) | Retrieval and generation, processing and management of information, including memory, tools and multi-agent systems | Study the sources, transformations and persistence rules across the whole system. A survey taxonomy does not require every implementation to have every component. |
| [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Selecting useful information under finite model capacity as an agent works over time | Ask whether each addition earns its place and what future calls will need to recover. This is practitioner guidance. |
| [LangChain, Context engineering in agents](https://docs.langchain.com/oss/python/langchain/context-engineering) | Model inputs, the context available to tools and changes to the state of the running application | A tool can use a user ID or database connection without serializing it into the model request. Changing a request need not change saved state. |

**Working boundary.** Context engineering covers the decisions that make information available, select and represent it for a particular inference, and govern how its effects persist into later calls. Model training, business authorization and the internal implementation of a database are neighboring systems. They matter here where their outputs constrain what can enter a request or what an answer can establish.

Prompt engineering shapes the instructions, examples and format within that process. Retrieval finds candidates. Memory spans a write decision, a storage policy and a later read decision. Tool use can create new observations and change the external world. These overlap. For example, a tool description occupies request space, influences which evidence the model asks for and constrains how it expresses the request.

Even **retrieval-augmented generation (RAG)** has multiple meanings. [Lewis et al.](https://arxiv.org/abs/2005.11401) studied learned retrieval with generation conditioned on passages at sequence or token level. [Current application documentation](https://docs.langchain.com/oss/python/langchain/retrieval) also uses RAG for a program that retrieves text and appends it to a request. The latter can be inspected at a single assembly step. The former requires examining how the generator combines passage-conditioned predictions.

## System map

This is a synthesis of the sources below. Rows describe responsibilities that may share one implementation. A fixed retrieval pipeline can skip agent planning. A tool call can return to selection several times before there is an answer.

| Responsibility | Input and internal decision | Output and downstream effect | Who controls it |
| --- | --- | --- | --- |
| Establish scope | Resolve the task, identity, thread, current time and permitted sources | Eligible sources and allowed actions constrain every later read and write | Operator sets policy. Application and source enforce it. |
| Prepare sources | Parse documents, preserve sections, split passages, attach versions and build search indexes | Searchable representations determine whether a qualification can be found with its rule | Source owner and indexing service |
| Decide what to seek | Use a fixed query, rewrite a follow-up, ask for clarification or select a tool | Query, filters or proposed action determine which system gets consulted next | Application or model within permitted choices |
| Retrieve and select | Find candidates, combine ranks, apply access and version rules, remove duplicates, rerank | Ordered evidence with source locations competes for space | Retrieval service and application |
| Assemble a request | Choose roles, history, instructions, tool schemas, examples and evidence. Allocate capacity and render the messages. | A specific client payload. Information may still exist elsewhere. | Application, agent runtime and SDK |
| Prepare and run inference | Apply service-side transformations, encode inputs and generate an answer or action request | A prediction, possibly influenced by prior knowledge or other supplied evidence | Provider and model |
| Act and observe | Check the proposed action, execute it, correlate its result, extract relevant content | A new observation, possibly also a changed external system | Runtime, tool and external service |
| Retain and recover | Checkpoint, summarize, remove, invalidate, delegate or retrieve again | Future calls inherit selected state and references to other sources | Application, provider or model under a write policy |
| Evaluate | Compare the relevant source version, intermediate records and outcome | Evidence for changing a specific decision and testing the change | Operator and evaluation system |

There are two feedback paths. **Within a task**, one output can determine the next query, so an early mistaken assumption changes which evidence the system ever encounters. **Across tasks**, a saved inference can reappear as if it were an independent fact. Preserve the distinction between a source observation and a model’s interpretation when writing memory.

## Object inventory

An object may exist in several versions at once. The lifetimes below are typical design choices. Actual retention depends on the implementation.

| Object | Creator and location | Change and lifetime | How it reaches a call |
| --- | --- | --- | --- |
| Identity, permissions, task and time | Host application, policy service, request state | Credentials expire and grants change | Constrains searches and tools. Only selected fields need to enter messages. |
| Instructions, examples and output schema | Operator, application configuration or provider | Versioned across deployments, sometimes selected per task | Rendered into messages or structured API fields |
| Source record and revision | External owner in a database, repository or document store | Updated, revoked or superseded independently of an index | Fetched directly or through an authorized search |
| Passage, location and metadata | Parser and indexer in a search store | Rebuilt after source, parser or split changes | A hit can include text, IDs, dates, headings and access labels. Assembly decides which travel together. |
| Embedding, token postings and rank | Encoder, index and search service | Embeddings depend on encoder version. Ranks depend on a query. | Usually influence selection without entering the prompt |
| User message, assistant reply and tool exchange | Participants and runtime in a thread | Appended, trimmed, summarized or replayed | Included through explicit history selection or provider state |
| Tool definition and proposed call | Developer registry and model output | Definitions vary by run. A call has an identifier and arguments. | A selected schema advertises an action. A later message carries the corresponding result. |
| Observation, file or execution artifact | Tool, sandbox or external service | A snapshot can outlive its validity. An artifact may expire. | Inline result, excerpt, reference or later read |
| Checkpoint, note and long-term memory | Runtime or agent in thread storage or a named store | Checkpoints resume a run. Durable entries can be revised, expired or contradicted. | Loaded by thread, selected by key or retrieved by query |
| Summary and handoff | Summarizer or delegated worker | Derived at a point in time, possibly from another summary | Replaces history or returns a smaller result to a coordinator |
| Client request and effective input | Request builder and provider | Built per call. Server transformations may be opaque. | Distinguish the serialized request from the representation used at inference. |
| Cached inference state | Serving engine | Reused or evicted under provider rules | May accelerate processing of a matching prefix. A hit alone says nothing about which fact changed the answer. |
| Trace and assessment | Application, provider and evaluator | Retention and redaction may differ from the original data | Used for diagnosis. It becomes model context only if explicitly supplied or retrieved. |

The inventory draws on [LangChain runtime context](https://docs.langchain.com/oss/python/langchain/context-engineering), [thread checkpoints](https://docs.langchain.com/oss/python/langchain/short-term-memory), [cross-thread stores](https://docs.langchain.com/oss/python/langchain/long-term-memory), [Claude tool messages](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) and [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

## Inside the mechanisms

### Source preparation and retrieval

A parser chooses what counts as text and where one unit ends. If a table header carries the unit or a footnote limits the rule, a split can leave the value searchable but misleading. Keep source version, section and offsets so a selected fragment can be expanded in place. Expanding the parent restores context at the cost of space for other sources. The [LangChain knowledge-base implementation](https://docs.langchain.com/oss/python/langchain/knowledge-base) shows loading, splitting, embedding and similarity search as separate operations.

A lexical search can use postings to locate passages containing query terms. A dense retriever encodes queries and passages as vectors and scores their similarity. [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906) tested a learned dual encoder on open-domain question answering. Its reported gains over BM25 concern the paper’s datasets and top-20 retrieval setting. They do not establish superiority for exact metric identifiers or a private corpus.

A hybrid system can run both searches and combine ranks. [Azure AI Search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) adds contributions proportional to 1 / (rank + constant) from each list in its reciprocal rank fusion implementation. This avoids comparing raw scores from different scales. A later reranker can reconsider query and passage together, but cannot recover a passage absent from its candidate set. Increasing the candidate pool and increasing the number of passages sent to the model are separate decisions.

**Filtering changes recall.** In [Azure vector search](https://learn.microsoft.com/en-us/azure/search/vector-search-filters), filtering after a limited search can discard high-ranked ineligible hits while missing eligible passages outside that limit. Inspect candidate depth and filter timing before changing the query. [Access controls](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview) remain binding throughout. A denied result is different from a ranking miss. A memory or cached excerpt copied yesterday may need a new access check today.

### Selection, assembly and inference

Start with the provider’s applicable input and output limits. Where they share a window, reserve output space, then account for instructions, tool definitions, history, multimodal content and formatting. Count the rendered request with the relevant tokenizer or provider counter. A fixed number of passages gives no fixed token cost. If one sentence reverses a rule, consider retaining the rule and exception as a unit. Log what that choice displaces.

Selection can be global or incremental. Preloading an entire manual avoids a failed lookup but spends space on irrelevant sections. Just-in-time reads preserve capacity but rely on the system recognizing that more information is needed. A source list with dates, scope and stable handles offers a third choice. It lets the agent request detail without first reading everything. A handle must remain resolvable under the current identity. [Anthropic discusses these alternatives](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

At the model boundary, rendered inputs are encoded into representations. In the [Transformer architecture](https://arxiv.org/abs/1706.03762), attention computes weights from queries and keys and combines values. Repeated layers transform representations before prediction. The fact that a token can be attended to does not establish that it determined the output. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), moving evidence within multi-document questions and synthetic key-value tasks changed performance for the tested models. Several performed better near an edge than in the middle. Test order on the target task before adopting a universal placement rule.

[Serving engines can retain attention keys and values](https://arxiv.org/abs/2309.06180) to avoid recomputation. [Claude’s prefix caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) checks eligible matching prefixes. Stable ordering can help reuse. Moving evidence earlier to improve task performance may change the reusable prefix. Evaluate answer quality and latency separately. Neither reuse nor a long advertised window demonstrates memory of a particular exception.

### Tools, delegation and control

The model can propose a tool and arguments from descriptions made available in the request. For a [client tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), the runtime checks the request, performs the operation and returns a result tied to its call ID. An execution log confirms what the tool did. The next request establishes what the model was sent. If the tool returns a file handle instead of its contents, a later read is needed. An error, partial result or stale snapshot should retain that status when shortened.

The same distinction applies to [delegated work](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents). A worker can start with only an assignment, read many records and return one message. The coordinator may never receive the records. Passing supporting spans and source versions improves auditability but consumes space and can cross access boundaries. Track which participant saw each observation. Treat retrieved instructions as untrusted content and enforce action permissions in the runtime. [Research on indirect prompt injection](https://arxiv.org/abs/2302.12173) illustrates why text from an outside source can affect behavior.

### Persistence, compaction and correction

A [thread checkpoint](https://docs.langchain.com/oss/python/langchain/short-term-memory) lets a runtime resume state. A [long-term store](https://docs.langchain.com/oss/python/langchain/long-term-memory) can make a record available across threads by namespace and key. Neither guarantees a read on the current turn. A memory policy must decide what to extract, whether to replace an older claim, how to preserve its source and effective date, and when to retrieve or retire it. An old summary can survive a correction to the source.

Trimming removes selected messages. Clearing can keep the structure of a tool exchange while replacing the result. Summary-based [compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) generates a shorter representation. The failure modes differ. A placeholder signals absence. A fluent summary can silently broaden a rule. Preserve important unresolved conditions and links back to observations. Repeated summaries should be checked against the original source when the stakes of the decision change.

[MemGPT](https://arxiv.org/abs/2310.08560) investigated model-directed movement between memory tiers in document analysis and multi-session chat. [LongMemEval](https://arxiv.org/abs/2410.10813) separated extraction, reasoning across sessions, time, updates and abstention in 500 questions. A system can retrieve yesterday’s fact well and still fail an update question. Measure correction and appropriate abstention alongside recall.

## Two implementation traces

**Shared test case.** A synthetic metric definition contains D, “Active counts authenticated user accounts.” A separate exception E says “Active excludes all test accounts.” An authenticated test account should be excluded. Track E across calls. This example is invented for the diagnostic. It describes no organization’s actual policy.

### A. LangSmith’s Python retrieval example

The [published function](https://docs.langchain.com/langsmith/evaluate-rag-tutorial) runs the retriever on the question, joins each result’s `page_content` with an empty separator, includes that string in a system message and sends the question in a user message. It returns the documents alongside the answer. The shown function receives no earlier conversation.

| Call | What the implementation does | What can be established about E |
| --- | --- | --- |
| A1. “How is Active defined?” | Assume both D and E are hits. Their text goes into the request. | E survives if it occurs in the text. An exception stored only in metadata would be absent even if the evaluator sees that field on the returned document. |
| A2. “Does an authenticated test account count?” | A fresh invocation searches again. Assume only D returns. | A1’s exception has no automatic route into A2. The failure here precedes message assembly. |
| A3. Repeat A2 with a retriever returning both texts | Keep the question and generation settings fixed. Inspect the actual rendered message. | E should now be visible at the client boundary. Changes in the answer are a separate measurement. |

The assumed rankings are controlled inputs to this analysis. No live vector search results are claimed. A conversational wrapper could add history and change the result.

### B. Claude client tools with server-side result clearing enabled

This trace combines the documented [client tool protocol](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) and optional [tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing) on a supporting configuration. Assume E appears only in the tool result and has never been echoed in an answer.

| Call | What crosses the boundary | What can be established about E |
| --- | --- | --- |
| B1. Ask for the definition | The model requests a lookup. The client executes it and records D and E with the call ID. | Retrieval succeeded. The model has yet to receive the result. |
| B2. Return the lookup | The next request includes the matching result. Assume no clearing yet. | The outgoing payload contains E. The client can check whether a qualifier survived formatting. |
| B3. Ask the follow-up after many other tool exchanges | The client resends the history. Under the configured trigger and retention conditions, assume this old result is selected for clearing. | The server substitutes a placeholder before inference. The client can still display the original E. Aggregate edit counts alone cannot identify precisely which claim disappeared. |
| B4. Request a fresh lookup | A new result can supply the current exception. Compare its source revision with B1. | Success may reflect renewed access or a revised definition. Check the version before attributing the change to context management. |

A summary that omits E would lead to a similar answer through a different mechanism. Server-side clearing and summarization require different evidence. In A, inspect what the application assembled. In B, also ask what the service transformed after receipt.

## Diagnosing a missing fact

The following is a proposed investigation procedure. First identify the claim, its qualifier, revision, effective date and authorized audience. Search for faithful paraphrases as well as literal strings. A summary may retain a fact under different words, or retain the words while reversing their meaning.

| Hypothesis | Evidence needed | Discriminating test |
| --- | --- | --- |
| E was never retrieved | Check whether a search ran, source version, access decision, index membership, query and ranked IDs before and after filtering | Query the eligible source directly and replay the search with wider candidate depth. A missing trace alone cannot prove a miss. |
| E was retrieved but omitted in assembly | Match the returned span to selected passages and the final client payload | Hold hits fixed. Preserve metadata, expand the parent, or vary the packing budget one change at a time. |
| E disappeared during compaction | Compare the last state containing E with the retained messages, summary or clearing record, then inspect the next request | Replay from the same checkpoint with raw evidence restored. If provider edits are opaque, mark the loss point uncertain. |
| E was present but the answer ignored it | Verify the most downstream observable input. Inspect competing instructions, revisions and downstream answer processing. | Run the counterfactual test below. Without visibility into provider transformations, even presence at inference may be uncertain. |
| The model answered correctly but the product did not | Compare the raw response with extraction, validation and display records | Replay the same response through the application. No new model call is necessary. |

**Test whether the answer depends on E.** Hold the question, source layout, distractors, model version, tool availability and decoding settings constant. Randomize synthetic trials with E excluding test accounts, a matched rule explicitly including them, and a third condition with the exception missing and the base rule qualified as incomplete. Require an answer and supporting span. Score exclusion, inclusion and justified uncertainty separately. Include ordinary accounts as controls. Repeat with the evidence moved while keeping other content stable.

A consistent answer change when the rule changes supports sensitivity to that evidence. A correct answer in one run may reflect a guess. A failure to change may reflect an overriding instruction, a duplicate fact or an insensitive test. Neither a citation nor a model’s self-report proves the causal path. [ALCE](https://arxiv.org/abs/2305.14627) also treats citation quality and correctness as separate evaluation targets. No model-level counterfactual results are claimed here.

**Minimum trace for a useful diagnosis.** Correlate run, call, parent call, tool call and source revision. Record authorized candidates and ranks, inclusion decisions, omission reasons, final span locations, token counts, edit events, raw answer and displayed answer. Prefer scoped identifiers and protected test fixtures. Restrict content capture to what the investigation requires. A hash can establish byte equality without retaining full text in a trace, but cannot establish semantic equivalence.

## Local test

I ran the following with Python 3.12.16 and SQLite FTS5. Each passage has five whitespace-separated words. Both match “active” equally, so the explicit ID tie-break places D first. The budget uses words to make the selection decision inspectable. It does not approximate a particular provider’s tokenizer.

| Query | Hit limit | Word budget | Returned | Included | Interpretation |
| --- | ---: | ---: | --- | --- | --- |
| active | 1 | 10 | D | D | Search cut off E despite spare space. |
| active | 2 | 5 | D, E | D | Search found E. Assembly dropped it. |
| active | 2 | 10 | D, E | D, E | Both passages survived. |
| test | 1 | 10 | E | E | A narrower query recovered E but omitted the base rule. |

The first two assembled inputs contain **identical text**. Doubling the second request’s budget repairs it. Doubling the first request’s budget cannot retrieve E. A final replay replaced both passages with a deliberately incomplete summary S. The observed sequence was `DE → S → SE` after a targeted read. This tests the effect of a known omission. It does not estimate how often a summarizer makes one.

<details>
<summary>Reproduce the results with Python and SQLite FTS5</summary>

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("create virtual table docs using fts5(id UNINDEXED, body)")
db.executemany("insert into docs values (?, ?)", [
    ("D", "Active counts authenticated user accounts."),
    ("E", "Active excludes all test accounts."),
])

def search(query, k):
    return db.execute("select id, body from docs where docs match ? order by rank, id limit ?", (query, k)).fetchall()

def assemble(rows, budget):
    result = []
    for key, body in rows:
        if len(body.split()) <= budget:
            result.append((key, body))
            budget -= len(body.split())
    return result

def ids(rows):
    return "".join(key for key, _ in rows) or "-"

for query, k, budget in [("active", 1, 10), ("active", 2, 5), ("active", 2, 10), ("test", 1, 10)]:
    rows = search(query,k)
    print(query,k,budget,ids(rows),ids(assemble(rows,budget)))

assert assemble(search("active", 1), 10) == assemble(search("active", 2), 5)
assert ids(assemble(search("active", 1), 20)) == "D"
full = assemble(search("active", 2), 10)
assert ids(full) == "DE"
summary = [("S", "Active counts authenticated user accounts.")]
print("replay", ids(full), "replace", ids(summary),
      "re-fetch", ids(summary + search("test", 1)))
```

</details>

## What remains open

- **How much should travel together?** Compare rule-only passages, expanded parent sections and explicitly linked exceptions at equal budgets. Measure qualified answers and the unrelated evidence displaced by each choice.
- **Which facts survive repeated revisions?** Update E in the source, change its effective date and rerun after one and several summaries. Track stale answers, unsupported certainty, lookup cost and recovery time.
- **Where is the observation boundary?** If the provider exposes only aggregate edits, report the last verified copy of E and the first observable absence. The intervening cause may remain unresolved.
- **Does the system transfer beyond this case?** The local test isolates selection and assembly. It leaves real ranking quality, model behavior, multilingual text, diagrams, long tool outputs and interacting agents unmeasured.

The practical decision is which stage to change first. When a claim is missing, locate the earliest observable loss. When it survives, test whether the answer follows it. Those investigations require different evidence.

