# Research · What changes in a fresh session?

[Guide 01.25](README.md)

## Question and answer

What changes when a new conversation uses the same repository? Earlier discussion need not be supplied, while retained project sources remain available to discover. Useful continuity requires context assembly and a handoff preserving evidence, progress and uncertainty. This guide defines its comparison explicitly; no universal runtime reset behavior is claimed.

Verified 2026-12-08 by opening the primary sources below. Product documentation is rolling; no application version was installed or runtime behavior tested.

## Findings

- **01.25 — conversation boundary.** Microsoft, *Understand context in AI agents*, updated 2026-12-02, [Why context matters](https://code.visualstudio.com/docs/agents/concepts/context#why-context-matters), [Context, knowledge, and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory), and [Context window and compaction](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction). Other chats do not automatically inherit history; persistent sources inform requests through inclusion or retrieval. Limit: VS Code documentation; new chat, resumed session and new workspace are different boundaries.
- **01.25 — configured persistence.** LangChain, *Memory overview*, [Short-term memory](https://docs.langchain.com/oss/python/concepts/memory#short-term-memory) and [Long-term memory](https://docs.langchain.com/oss/python/concepts/memory#long-term-memory). LangGraph separates checkpointed thread state and cross-thread stores. Limit: one framework's model; retention depends on configuration and backing storage.
- **01.25 — reconstructing progress.** Justin Young / Anthropic, *Effective harnesses for long-running agents*, 2025-11-26, [Getting up to speed](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#getting-up-to-speed), and *Incremental progress* under Environment management. The web-app engineering example uses progress records, Git history and startup testing to orient later sessions. Limit: reported engineering experience with Opus 4.5/Claude Agent SDK; no universal effectiveness or current benchmark claim.

## Teaching decisions and limits

The previous [memory guide's evidence](../09-what-is-memory/research.md) owns the wider distinction among training, current context and external memory. Here the new contribution is a boundary comparison and an actionable handoff. The checklist, stop condition and recommendation to reopen authoritative sources are our engineering recommendations. The July-only 30-day rule, decision v1 and August follow-up are synthetic continuity examples; no complete churn specification, actual file, actual approval, executed test or observed recovery is implied.

No material evidence gap remains for this bounded explanation. No hands-on exercise, recall accuracy measurement, storage retention test, permission setup, resumed process or deployment has been validated. Tool operation follows later in the collection.
