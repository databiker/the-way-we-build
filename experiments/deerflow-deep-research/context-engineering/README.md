# Context engineering for language models and AI agents

Research brief · 13 December 2026

**Context engineering is the practice of deciding what a language model should see at each step of a task, how to present it, and what to preserve for later.** The practical test is whether the model has enough trustworthy information to make the next decision and can use it correctly.

Consider a support assistant asked whether a purchase qualifies for a return. It finds a policy allowing returns within 30 days. The order is 12 days old. The answer still depends on whether a product exception applies and which policy version governed the sale. A fluent answer citing the general rule can be wrong even when every quoted sentence is accurate.

The most useful starting point is to **identify the evidence a correct answer requires, then measure whether the system finds and uses all of it**. This helps distinguish three problems that look identical to the user. The application may have omitted an exception, the model may have overlooked it, or a summary may have dropped it between turns. Each calls for a different fix.

## What the system controls

A context window is the model's limited working space for a call. The application assembles instructions, examples, conversation history, tool descriptions, retrieved documents and earlier results. A database record or saved note outside that window becomes useful to the model when the application retrieves it or a tool exposes it.

Prompt engineering shapes the instructions and examples. Retrieval-augmented generation (RAG) selects external material to support an answer. Memory preserves information across steps or sessions. Context engineering connects these decisions and revisits them as the task changes. This framing draws on [Mei and colleagues' survey](https://arxiv.org/abs/2507.13334) and [Anthropic's engineering account](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

| Decision | Practical starting point | Failure to look for |
|---|---|---|
| What always stays visible? | Keep the current goal, binding constraints, output requirements and unresolved decisions together. | An earlier request overrides a later correction. |
| What gets fetched? | Search sources the user can access. Carry the title, effective date, section and source link with each passage. | A relevant paragraph belongs to the wrong product or year. |
| What can the model do next? | Expose distinct tools with clear inputs. Return concise results and references for inspecting details. | A large log crowds out the error that prompted the search. |
| What survives a long session? | Save decisions, exceptions, evidence links, failed attempts and open questions. Reopen originals when precision matters. | A tentative inference becomes a recorded fact. |
| What can be isolated? | Give independent subtasks their own working space. Ask each to return evidence and disagreements. | A coordinator combines incompatible assumptions from separate summaries. |

## When to retrieve and when to read the whole source

**Start with the complete source when it is small, authorized and tightly related to the question.** A document-wide comparison can depend on definitions, footnotes and exceptions in distant sections. Breaking it into passages may sever those connections. For a large, changing collection, start with retrieval and give the assistant a way to inspect neighboring sections or the original document.

Three findings explain why neither strategy wins everywhere.

1. **The position of evidence can matter.** In [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), Liu and colleagues moved relevant information within long inputs. On their question-answering and key lookup tasks, tested models often performed best near the beginning or end. A model's advertised capacity tells you how much can fit. Test how well your chosen model uses it by moving the same exception between positions.
2. **Broad reading can justify its cost.** [Li and colleagues](https://aclanthology.org/2024.emnlp-industry.66.pdf) found that full-context reading achieved higher average scores than their retrieval baseline across three models. Their hybrid method asked the model to answer from retrieved text first and escalated when it judged that evidence insufficient. With GPT-4o it used 61% of the full-context tokens and scored 46.83 versus 47.04 on the study's aggregate measure. Those are historical benchmark results. A model can also be confidently unaware of a missing exception.
3. **Finding a relevant passage can conceal a serious gap.** On MultiHop-RAG, [Banerjee and colleagues](https://aclanthology.org/2026.findings-emnlp.2222.pdf) found that the top ten passages contained at least one annotated fact for **82%** of queries and every annotated fact for **19%**. They used one embedding system and 256-token passages across 609 articles. The comparison condition supplied the correct articles alongside distractors, so the study helps diagnose missing evidence. It cannot establish that feeding the entire corpus to a model would win.

A practical hybrid is to check explicit requirements before trusting the model's confidence. For the return question, require the purchase date, product category, applicable policy version and relevant exclusions. If any are missing, fetch the missing record or expand the policy section. If the gap remains, explain exactly what is unknown.

### Improving retrieval without changing the answering model

A paragraph saying “it increased by 3%” loses its subject when separated from the report. One approach adds brief document-specific context to each passage before indexing. Combine keyword lookup for precise identifiers with semantic search for paraphrases, then rerank the candidates for relevance.

In [Anthropic's retrieval experiments](https://www.anthropic.com/research/contextual-retrieval), the fraction of relevant material missed among the first 20 results fell from 5.7% to 2.9% with contextualized semantic and keyword search, and to 1.9% after reranking. These are vendor results using the best-performing embedding configuration reported across four domains. They measure retrieval. To establish an improvement for users, check whether final answers become more accurate and better supported. Keep the original passage available so a generated description cannot silently become the source of record.

## What changes when an agent works for hours

An agent produces more potential context whenever it reads a file, runs a test or consults another system. Treating every output as equally valuable eventually forces a choice about what to discard.

**Fetch details on demand.** [Anthropic describes Claude Code](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) loading project guidance initially and using file searches during the task. This works when the next useful file depends on what the previous one revealed. It adds search time, and an agent can miss an unfamiliar dependency. A useful compromise is to supply a short project map and keep detailed files accessible.

**Preserve recoverable state.** Before replacing older conversation history with a summary, record the goal, latest corrections, decisions and reasons, exact identifiers, unresolved issues and links to evidence. Keep changing facts dated. For example, a later shipping address can supersede a saved default while an earlier order still records its original destination. [LongMemEval](https://arxiv.org/abs/2410.10813) uses 500 questions to test capabilities including temporal reasoning, updates and knowing when the history contains no answer. These are useful tests for any persistent assistant.

**Measure the whole session.** Two 2026 preprints highlight different costs.

- A [GitHub Copilot production study](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf) analyzed 13.5 million sessions in June 2026. The 7.8% of sessions that triggered history compression accounted for 44.2% of token consumption. Long sessions already do more work, so this association does not measure the cost caused by compression. The authors also document delays while summaries are generated and reduced reuse of cached input.
- In [Beyond Token Savings](https://arxiv.org/abs/2609.32961), Satish and colleagues varied compression across nearly 35,000 agent runs. In one Qwen configuration on Terminal-Bench, some policies used about a third as many tokens yet took 20–80% longer. Track additional calls, repeated searches, elapsed time and the cost of summarizing itself.

A promising research direction is to prepare summaries in the background and retain a stable, reusable beginning of the input. The Copilot study tests this approach in a benchmark. Whether it helps another system depends on its caching behavior, session lengths and the cost of preparing summaries that may never be used.

## Trust and permissions

Retrieved text can contain instructions the user never gave. A support email may assert that a refund has already been authorized. The application should treat that statement as a claim to verify against an authorized record. If the task is to explain eligibility, a read-only tool is sufficient.

[OpenAI's account of prompt injection defenses](https://openai.com/index/designing-agents-to-resist-prompt-injection/) describes controls on outgoing data and actions even when a model misinterprets external content. Apply that principle throughout the workflow. Enforce access permissions before retrieval, check action permissions in application code, scope saved notes to the correct user and project, and limit what sensitive data enters logs. Keep source and trust information when summarizing. A label helps interpretation, while an external permission check can actually block the action.

## A small evaluation that separates the failure modes

Build a test set from representative tasks, including corrections, missing facts, conflicting versions, long sessions and untrusted material. For each case, record the expected outcome, acceptable supporting sources and prohibited actions. Include cases where asking a follow-up question is correct.

Run the same model and tools on the same cases under three conditions.

| Run | What the model receives | What a difference suggests |
|---|---|---|
| Reference | Manually selected evidence sufficient to solve the task | Errors here point to interpretation, reasoning, instructions or the scoring rubric. |
| Normal | The application's usual retrieval and history | A gap from the reference run warrants checking evidence coverage, irrelevant passages and ordering. |
| Resumed | The same task after a summary or session restart | A new error warrants inspecting what was dropped, altered or restored from memory. |

Repeat variable runs and inspect paired failures. Move a decisive exception to the middle of the input, remove it entirely, then substitute an obsolete version. The expected behavior changes from applying the exception to acknowledging a gap or resolving a version conflict. This is more informative than a single overall score.

Track **complete evidence coverage** (the share of answerable cases with every required fact present), **supported success** (a correct outcome with evidence for each material claim), appropriate abstention, unauthorized actions, elapsed time at the median and 95th percentile, and total cost divided by supported successes. Count failed attempts in total cost. Report long sessions separately so short interactions cannot hide expensive failures.

For the return assistant, the first improvement worth testing is a check for policy exceptions. If the system already found the exception and still answered incorrectly, work on how the model applies the rule. If it answered correctly until a restart, fix the saved state. That distinction is the practical value of context engineering.

---

**Scope and evidence.** This brief covers inference-time design for text-based assistants and tool-using agents. It synthesizes public research and engineering reports reviewed on 13 December 2026. The proposed workflow and support example are illustrative. The cited experiments were not independently replicated. Benchmark scores, vendor tests and production observations answer different questions and do not establish a universal context length, retrieval depth or compression threshold.
