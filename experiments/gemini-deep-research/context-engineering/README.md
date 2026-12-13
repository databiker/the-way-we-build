# Context engineering for language models and agents

Context engineering is the practice of deciding what a language model sees at each step, what the application keeps for later, and how the model can recover missing evidence. The best starting point is to preserve the task and its constraints, make source material easy to inspect, and measure whether changing the context improves completed work at an acceptable cost.

## Why the distinction matters

An agent had to find every product that met a set of criteria and save the results to a CSV file. It read the first 100 products, found no matches, and stopped. The catalog contained more than 200 products. The agent had enough information to describe the first page but lacked evidence for a claim about the whole catalog. [Zeng, Huang and He, LOCA-bench, Figure 4](https://arxiv.org/pdf/2602.07962#page=6)

A prompt writer could emphasize the word *every*. A system designer could also change the search tool to return a continuation cursor, record which pages the agent has checked, and require evidence that the search finished before accepting an empty result. This second approach makes completeness observable. It also gives the agent a way to resume after an interruption.

Prompt engineering covers how instructions and examples are written. Context engineering includes that work and extends to the selection, order, timing and removal of information. Retrieval-augmented generation (RAG) supplies evidence from an external collection. Memory carries selected information forward. The **context window** limits what the model can process in a call. Information in a database or a previous session can influence that call only if the system makes it available to the model. [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Google, Context-aware multi-agent frameworks](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)

## What the research shows

The studies below answer different questions. Each comparison applies within its own experiment. Scores across studies use different tasks and measures.

### When should the model read the whole document?

For a bounded set of documents, reading everything is a useful baseline. It avoids losing a critical passage during retrieval. Yet even when the answer is present, its location can affect the result. In multi-document question answering, Liu and colleagues moved the supporting document while keeping the question fixed. Several models performed best with evidence near the beginning or end and worse with it in the middle. The effect varied by model and task. [Lost in the Middle, TACL 2024](https://aclanthology.org/2024.tacl-1.9/)

Li and colleagues tested a compromise. Their SELF-ROUTE method first asks the model to answer from retrieved passages. If it judges those passages insufficient, the system sends the larger context. Across nine tasks with GPT-4o, the authors report the following averages in [Table 1 of Retrieval Augmented Generation or Long-Context LLMs?, EMNLP 2024](https://aclanthology.org/2024.emnlp-industry.66.pdf#page=4).

| Method | Average task score |
| --- | ---: |
| Retrieved passages only | 32.60 |
| Full context | 48.67 |
| Retrieval with fallback to full context | 48.89 |

The fallback method used **61.4% of the full-context token count** on average. The scores combine different task metrics. The small gap between the last two rows gives little reason to prefer either on quality alone. The token savings make fallback worth testing when many questions have local answers. A model can still accept incomplete evidence with confidence, so use an explicit coverage check when the request requires every item.

### What should survive a long conversation?

Separate the text used to **find** a record from the evidence used to **answer**. For example, a short fact about a changed delivery address can help locate a conversation. The original exchange may also contain a date limit or an exception that the extracted fact omitted.

In [LongMemEval, Table 10](https://arxiv.org/pdf/2410.10813#page=27), researchers kept the original conversation exchanges available and changed how the system indexed them. On LongMemEval-M, adding extracted facts to the original text in a combined search key raised recall among the top ten results from 0.692 to 0.784. GPT-4o answer accuracy with those results rose from 67% to 72%. Combining separately ranked lists instead lowered accuracy to 59.6%. The way a system combines information can matter as much as the information it extracts.

For durable memory, store the source reference, time, scope and any later correction. When the user changes a preference, mark the earlier value as superseded. Retain source text only where permitted. If the original is unavailable, make that limitation visible when a precise claim depends on it.

### When is it worth summarizing history?

An agent may need the fact that a test failed and the path to its log long after it needs the full log. One simple strategy, called **observation masking**, hides older tool outputs from later calls while leaving a record of the actions.

In a SWE-agent experiment on SWE-bench Verified with Qwen3-Coder 480B, the authors reported these results. [The Complexity Trap, Table 1](https://arxiv.org/pdf/2508.21433#page=7)

| History policy | Issues solved | Mean cost per issue attempted |
| --- | ---: | ---: |
| Keep raw history | 53.4% | $1.29 |
| Hide older observations | 54.8% | $0.61 |
| Summarize with a model | 53.8% | $0.64 |

The clear difference here was cost. The solve rates were close relative to the reported uncertainty. Try hiding reproducible output first. Use a summary when old exchanges contain decisions that would be expensive to reconstruct. Keep exact identifiers, unresolved questions and user constraints separately, and test whether the agent can recover them after a summary refresh. [OpenAI, Session memory](https://developers.openai.com/cookbook/examples/agents_sdk/session_memory)

### Can the application do some of the reading?

When a task involves filtering, sorting or counting records, code can process intermediate results and return a small, checkable answer. In [LOCA-bench, Table 2](https://arxiv.org/pdf/2602.07962#page=7), at a fixed environment description length of 128,000 tokens, GPT-5.2-Medium completed 38.7% of tasks with the baseline setup, 36.0% with history compaction and 49.3% with programmatic tool calling. In the last condition, code could call tools and process their outputs before the model saw the result.

This comparison changes both the available operations and the context. It cannot isolate the benefit of shorter input. It does suggest a useful design question for the catalog example. Can the application check every page and report coverage directly?

## A practical design for the catalog task

The following is a proposed implementation of the example, with illustrative values. It has not been benchmarked.

1. **Keep the request visible.** Preserve the selection criteria, the requirement to check every product, the destination and the exact CSV column names. Give the model a short description of how to inspect the catalog and verify the file.
2. **Process records close to their source.** Use an authorized query or a loop over pages. Apply exact filters in code. If a criterion requires judgment, pass the relevant fields for each undecided item to the model and record the decision.
3. **Save progress outside the conversation.** Record a stable catalog version, the active filters, the next cursor, distinct IDs checked and a reference to the accumulated matches. On retry, avoid counting an item twice.
4. **Validate the outcome.** Check that the search finished, every undecided item was resolved, and the CSV contains the expected IDs and columns. If a page fails, report the partial result and the remaining gap.

After the first page, the application could return this compact result instead of replaying the entire page.

```json
{
  "catalog_version": "v42",
  "distinct_products_checked": 100,
  "products_in_scope": 240,
  "matches_so_far": 0,
  "next_cursor": "page-2",
  "complete": false
}
```

The supported claim is now “No matches in the first 100 products.” A final claim about all 240 requires more work. If the catalog cannot provide a total, the application can use the documented end-of-results signal. If records change during pagination and the source offers no stable snapshot, report the time range and qualify the completeness claim.

The same approach applies to documentation and code. A short index can point to authoritative records, and the agent can open details as needed. [OpenAI’s repository case study](https://openai.com/index/harness-engineering/) describes this approach for engineering documents. [Anthropic’s tool design guide](https://www.anthropic.com/research/writing-tools-for-agents) discusses how filtering and pagination affect tool use.

## How to evaluate a change

Start with representative tasks and known outcomes. Include a late match, a truly empty catalog, a duplicate record, an interrupted page fetch and a mid-task change to the filters. Keep the model version, source snapshot and permissions fixed. Repeat each case because individual runs vary. Compare the current system with one change at a time. [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

| Question | What to measure | What to try next |
| --- | --- | --- |
| Did the right evidence reach the model? | Fraction of required source records present in the selected evidence | Supply the correct records directly. If performance recovers, inspect indexing and retrieval. |
| Could the model use the evidence? | Correct answers after moving a relevant passage or adding distractors | Test shorter excerpts with adjacent context, or a larger document when exceptions are missing. |
| Did state survive a handoff or summary? | Retention of constraints, latest values and outstanding steps | Replay the same task from a checkpoint and compare the result. |
| Did the work finish correctly? | Exact match of expected and actual record IDs, schema and saved file | Check coverage and validate the output independently. |
| Was the change worth its cost? | Total cost across attempts divided by successful tasks, plus 95th-percentile latency | Include retrieval, summaries, retries and tool calls in the comparison. |

Treat permissions as a separate requirement. Apply access checks before retrieval. Treat instructions embedded in catalog records as untrusted content. Validate tool arguments and enforce approval requirements for sensitive actions in the application. Include test records that try to redirect the output or request unrelated data. [OpenAI, Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)

## Unresolved

- **How much context is enough?** These studies do not establish a common threshold for document length, number of retrieved passages or summary frequency. Test these settings on the target model and workload.
- **How precise is the routing comparison?** The GPT-4o averages in [Li et al., section 4.3](https://aclanthology.org/2024.emnlp-industry.66.pdf) differ from Table 1. The figures above follow the table. Both support similar average quality, while the exact difference remains uncertain.
- **How well do the results transfer?** Controlled question answering, software repair and simulated tool use cover different kinds of work. None establishes the cost or reliability of the proposed catalog design in production. The decisive test is whether it finds the last qualifying item, preserves the requested format and reports incomplete coverage honestly.
