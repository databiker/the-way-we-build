# What is memory?

**Guide ID:** 01.11

**Status:** Illustrated draft

Memory lets an agent retain information for later use. In a system with **persistent memory**, selected facts, preferences or progress notes can survive beyond the current conversation. The system saves them outside the model's active context and brings relevant information back when needed. Anthropic describes this pattern as structured note-taking. [Anthropic: structured note-taking](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#structured-note-taking)

![Three illustrated panels distinguish model training, an active folio containing July's rule, and saved records. A read arrow brings the approved project rule into current context; a save arrow writes a selected follow-up note into persistent memory.](01.11-what-is-memory.png)

The picture separates four things that can otherwise sound like the same kind of remembering:

| Source | Role in the example |
| --- | --- |
| Model training | General knowledge and skills learned before this request. It does not automatically contain this project's approval. |
| Current context | The question and information supplied for this particular model request: here, July's rule is open in the working folio. |
| Project record | The stored approval: “July only” and “30 days inactive.” Reading it supplies evidence for the answer. |
| Persistent memory | A selected note for later work: “Next: check August,” with a reference to the July rule. |

Microsoft distinguishes trained knowledge, request context and separately stored memory. Including a correction in a conversation can guide a response, but does not itself update the trained model or establish memory in another chat. [Microsoft: context, knowledge and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory)

Follow the arrows. **Read** brings the project record into current context. **Save selected note** writes a reminder outside it. A later request would need to read that reminder too. Saving and retrieval are separate actions: a stored notebook is useful only if the system can find and read the relevant entry. A project record can supply context without having been created as an agent memory; a memory note can point to that record without replacing it. The books and folio illustrate these roles, rather than the physical layout of a model.

These are invented teaching records, continuing the earlier July example, not a captured agent run or a complete churn definition. The approved record establishes July's rule. The memory note establishes only a next action. It cannot approve an August rule. For consequential work, we recommend reopening the authoritative source and checking its revision and scope, even when a saved note sounds certain.

Memory's lifetime and reach depend on the runtime and storage. For example, LangGraph distinguishes thread-scoped state from long-term memory shared across conversations through configured stores. Its terminology describes that framework; other systems can retain and share different information. [LangGraph: memory overview](https://docs.langchain.com/oss/python/concepts/memory#long-term-memory)

In a fresh conversation, unsupplied discussion is unavailable, while saved records may remain discoverable if access and retrieval are available. Do not infer recall from the fact that a file exists. The next guide examines what a fresh session can recover and what a handoff must preserve. [Microsoft: conversation scope and context](https://code.visualstudio.com/docs/agents/concepts/context#why-context-matters)

**Saved information helps only when it is brought back into context.**

[Topic overview](../README.md) · [Supporting research](research.md)
