# What is a context budget?

**Guide ID:** 01.23

**Status:** Illustrated draft

A **context budget** is a plan for sharing a model request's finite token capacity between input and generation. Instructions, the current task, selected conversation history and retrieved information all consume input space. The reply needs room too; reasoning models can also use tokens for reasoning that you do not see in the answer. The exact accounting depends on the model and runtime. [OpenAI: managing the context window](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

![Two illustrated folios share an invented 10,000-token window. Each includes 1,000 tokens for instructions and the task and 2,000 for selected history. A 6,000-token whole report leaves 1,000 for generation; 4,000 tokens of relevant excerpts, including the rule and its approval, leave 3,000. Unrelated pages remain outside the second folio.](01.23-context-budget.png)

The two folios answer the same question: explain July's approved churn rule. The left includes the whole report. On the right, selected excerpts retain the rule and the approval that establishes its applicability. Unrelated pages stay outside the request, available to retrieve later. This is an invented allocation example, not a measured tokenizer result, a product limit or a recorded model run.

Follow the arithmetic. With the whole report, input uses 1,000 + 2,000 + 6,000 = **9,000 tokens**, leaving **1,000** of the illustrative 10,000-token capacity for generation. Selecting 4,000 tokens of sufficient evidence reduces input to **7,000** and leaves **3,000**. The model has the same capacity in both cases. Choosing what enters the request changes the room left within it.

Suppose the task needs a 3,000-token generation allowance. The left allocation cannot accommodate it. The right can, provided the model's separate output limit also permits it. A large context window does not imply equally large maximum output. For a reasoning model, the generation allowance must cover any counted reasoning as well as the visible answer; it does not promise a 3,000-token answer. OpenAI's `max_output_tokens` caps generated tokens, including reasoning, and a response can finish incomplete when that cap or the context limit is reached. [OpenAI: allocating generation space](https://developers.openai.com/api/docs/guides/reasoning#allocating-space-for-reasoning)

The useful choice is **sufficient evidence**, not the shortest excerpt. Dropping the approval would save space while losing the reason to trust this rule for July. A task comparing revisions would need different evidence. Anthropic's context-engineering guidance recommends focused information that still fully describes the intended behavior; our two allocations illustrate that tradeoff rather than prove a particular allocation improves answer quality. [Anthropic: the anatomy of effective context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context)

Before adding a long input, make a simple budget:

1. Identify the chosen model/runtime's context capacity and output limit. Account for the full assembled request, including instructions and tool-related material, rather than just the text you paste.
2. Leave a generation allowance appropriate to the task and any reasoning. Use the product's token count or the appropriate tokenizer when available; invented round numbers are only for this picture.
3. Fit the evidence around that allowance. Select relevant sections, keep their source and applicability, or retrieve more as needed. If necessary evidence cannot fit, change the plan instead of silently dropping it.

In VS Code, the runtime assembles several sources of context and manages finite capacity. Exact behavior varies by application; a file on disk is not automatically part of every request. Recheck the budget as history and tool results accumulate. [Microsoft: context assembly and limits](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction)

The folios show capacity planning, not a guarantee of correctness. The next guide explores what happens as context grows too large.

**Every input token uses space that generation could need.**

[Topic overview](../README.md) · [Supporting research](research.md)
