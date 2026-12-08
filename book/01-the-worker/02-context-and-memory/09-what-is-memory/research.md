# Research · What is memory?

[Guide 01.11](README.md)

## Question and answer

How do trained knowledge, active context, project records and persistent agent memory differ? Memory retains information for later use. This guide focuses on external persistence and retrieval, rather than treating the model as a person who automatically remembers every chat. A stored project source and a selected memory note can both later supply context; they have different authority.

Verified 2026-12-08 by opening the primary sources below. Product documentation is rolling and behavior remains runtime/configuration dependent. No empirical performance or universal recall claim is made.

## Findings

- **01.11 — source lifetimes.** Microsoft, *Understand context in AI agents*, sections [Context, knowledge, and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory), [Why context matters](https://code.visualstudio.com/docs/agents/concepts/context#why-context-matters), and [How VS Code assembles context](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context). The source table distinguishes model training, current request context, saved history, custom instructions and memory. Adding context does not itself update model training or establish memory in other chats. Other chats do not automatically inherit conversation history; saved information must be retrieved. Limit: documented VS Code behavior and conceptual distinctions, not a guarantee for every runtime; separate provider policies govern retention and training.
- **01.11 — external note pattern.** Anthropic Applied AI team, *Effective context engineering for AI agents*, 2025-09-29, [Structured note-taking](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#structured-note-taking). Notes persist outside the context window and are later brought back. Examples include progress notes and NOTES.md. Limit: an engineering pattern and reported examples, not proof that every runtime saves automatically or that every note is accurate.
- **01.11 — scope varies by system.** LangChain, *Memory overview*, [Short-term memory](https://docs.langchain.com/oss/python/concepts/memory#short-term-memory) and [Long-term memory](https://docs.langchain.com/oss/python/concepts/memory#long-term-memory). LangGraph uses thread-scoped checkpointed state and stores for cross-thread memory. Limit: framework terminology; persistence depends on the configured backing storage. No setup or deployed behavior was tested.

## Teaching decisions and limits

The generic definition covers retention for later use; persistent external memory receives the emphasis required here. Project records are authoritative only by the project's approval process, not by being retrieved. Reopening the source and checking applicability is our recommendation. July's 30-day example and August follow-up are synthetic; neither is a complete churn specification. Retrieval can read an existing approved record without converting it into an agent-authored memory. Detailed fresh-session comparison belongs to 01.25; save-and-reload context management belongs to 01.06.

No material open evidence gap for these bounded claims. This work did not run a memory implementation, test recall accuracy, evaluate storage security, or validate an end-to-end exercise.
