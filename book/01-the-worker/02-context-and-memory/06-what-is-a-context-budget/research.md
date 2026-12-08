# Research · What is a context budget?

[Guide 01.23](README.md)

Verified 2026-12-08. Scope: token allocation for one model request; product details vary by model, snapshot and runtime. No universal allocation or empirical performance claim is needed.

## Finite capacity and distinct limits

- **Finding — 01.23:** Input and generated tokens share context capacity; maximum output is a separate model limit. **Evidence:** OpenAI, [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window), “Managing the context window” and “Managing context for text generation,” current API documentation, accessed 2026-12-08. **Limit:** This documents OpenAI accounting, including reasoning where applicable; it does not establish identical behavior in every product. The guide gives no current model-specific capacity. Its definition of a budget as an allocation plan is our teaching vocabulary.

## Reasoning and generation allowance

- **Finding — 01.23:** OpenAI reasoning tokens occupy context. The Responses API's `max_output_tokens` caps generated tokens, including reasoning; generation can finish incomplete at the cap or context boundary. **Evidence:** OpenAI, [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning#allocating-space-for-reasoning), “Controlling costs,” “Managing the context window,” “Allocating space for reasoning,” current API docs, accessed 2026-12-08. **Limit:** Counted generation is more than a visible answer; additional non-visible formatting can count too. Treatment of prior reasoning differs across models and configurations. This guide does not teach those configurations or recommend a fixed numerical reserve.

## What the input contains

- **Finding — 01.23:** VS Code assembles user messages, history, instructions, references and tool outputs; these consume finite context space. The workspace index itself does not insert the whole project. **Evidence:** Microsoft, [Understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context), “How VS Code assembles context,” “Workspace indexing,” “Context window and compaction,” page dated 2026-12-02, accessed 2026-12-08. **Limit:** Runtime behavior varies. The guide's checklist recommends checking the actual assembled request and chosen model rather than trusting pasted-text counts alone.

## Selection must preserve sufficiency

- **Finding — 01.23:** Anthropic recommends focused high-signal context while preserving enough information to describe the intended behavior. **Evidence:** Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context), 2025-09-29, “The anatomy of effective context,” especially the clarification that minimal need not mean short; accessed 2026-12-08. **Limit:** Engineering guidance, not a controlled result showing that this guide's numerical allocation improves accuracy. The guide claims capacity arithmetic only.

## Worked allocation and illustration limits

Our synthetic task continues the preceding guides: explain July's approved churn rule. It needs both the rule and its approval. All numbers are invented: capacity 10,000; instructions/task 1,000; history 2,000; retrieved evidence 6,000 or 4,000. Input totals 9,000 or 7,000 leave 1,000 or 3,000 for generation. The fictional categories stand for complete input accounting; actual requests also include formatting and tool-related material. The illustration's equal-sized folios represent the same capacity; blue spaces are qualitative, not proportional token charts. Count actual requests using the relevant tooling. Selection must retain necessary evidence; neither fit nor inclusion proves correctness. No live API, tokenizer or model-performance experiment was performed.

## Open questions

None required for the bounded conceptual explanation. Model-specific accounting, oversized-context behavior, compaction and durable memory belong to later guides or product documentation.
