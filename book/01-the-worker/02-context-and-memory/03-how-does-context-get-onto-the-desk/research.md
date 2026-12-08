# Research · How is context assembled?

[Guide 01.21](README.md)

## Evidence

Verified 2026-12-08 against live official documentation; no fixed VS Code release is claimed.

- **Assembly and runtime variation.** Microsoft, [Understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context), “How VS Code assembles context,” “Implicit context,” and “Context, knowledge, and memory”: multiple sources enter each request; inclusion depends on harness/settings, and history may be summarized. Limits: documents VS Code, not a universal protocol or guaranteed complete visibility.
- **Available versus included.** Microsoft, [How Copilot understands your workspace](https://code.visualstudio.com/docs/agents/reference/workspace-context), “Search and read tools”: discovery uses available tools and does not ensure every relevant file is found. Indexing does not place the whole repository in each request. Limit: availability, indexing and exclusions affect results.
- **Later input.** Microsoft, [Understand AI agents](https://code.visualstudio.com/docs/agents/concepts/agents), “How the concepts fit together” and “Agent loop”: a tool action's result returns as context for a later decision; the harness coordinates the loop. Limit: the pictured file-read trace is constructed, not an executed product demonstration.
- **Context engineering.** Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), 2025-09-29, “Context engineering vs. prompt engineering” and “Context retrieval and agentic search”: context management spans repeated inference calls; references can support loading content on demand. Limit: engineering guidance, not a universal optimal assembly strategy or measured advantage claimed here.

## Scope and illustration limits

The 30-day churn rule and monthly-churn conversation are hypothetical. The picture groups ingredients without prescribing role serialization, message order, selection algorithm or fixed allocation. It shows the post-read request; the lower sentence distinguishes the earlier tool request. It does not assert that every runtime exposes all assembled input. Selection quality, retrieval mechanisms, budgets, compaction and durable memory belong to neighboring guides.

Shared framing: [Harness engineering research](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md).
