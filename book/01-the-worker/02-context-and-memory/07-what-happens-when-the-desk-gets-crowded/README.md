# What happens when context gets too large?

**Guide ID:** 01.24

**Status:** Illustrated draft

As a conversation grows, messages and tool results compete for the same finite context window. The software running the agent has to keep each model request within its limits. Two ways to make room are **trimming**, which removes selected material, and **compaction**, which replaces a longer history with a shorter representation. In VS Code, older conversation is automatically compacted into a summary as the limit approaches; earlier details can be summarized or omitted. [Microsoft: context window and compaction](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction)

![Three illustrated folios compare growing conversation history with trimming older messages and compacting them into a summary. The original history includes a 30-day inactivity rule and its July-only scope. The summary retains the rule but leaves its scope uncertain. Below, a saved approved record remains separate; reading it supplies both details to the next request.](01.24-context-too-large.png)

Look at the three folios as a comparison, not three required steps. The crowded history contains two consequential details: “30 days inactive” and “July only.” In the **Trim** panel, older messages leave the working context. In **Compact**, the summary carries the inactivity threshold forward, but its July-only scope is uncertain. Compaction tries to retain useful state; it does not guarantee every detail survives. Anthropic describes this selection tradeoff and warns that aggressive compaction can lose information that matters later. [Anthropic: compaction](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#compaction)

That difference could change an answer. If the next question concerns August, a summary saying only “Use 30 days inactive” is insufficient evidence that July's rule still applies. The amber “July only?” note marks a detail to verify. This is an invented failure example, not a claim that a particular product always drops dates or a recorded agent run.

The lower strip shows why a **saved record** matters. Reducing the conversation supplied to a model need not change an approved project file. Current context and saved history have different lifetimes, and the model sees only the portion included in its request. A retained file can be read again when its details are needed. A record must actually have been saved and remain accessible; compaction does not create an authoritative archive for you. [Microsoft: context, knowledge and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory)

In this example, read the saved approved rule and bring its threshold **and applicability** into the next request. It establishes July's rule. It does not establish an August rule: find the applicable approval, or report that it is unknown. If the source conflicts with the summary, check the source's authority and revision before using it. Keeping that source reference with a short handoff is our engineering recommendation, so later work can recover the evidence rather than rely on a paraphrase.

Exact behavior depends on the software and configuration. A compacted representation need not even be readable prose: OpenAI's Responses API can carry state in an opaque encrypted compaction item. The folios illustrate a summary-based approach, not a universal storage format or retention policy. [OpenAI: compaction overview](https://developers.openai.com/api/docs/guides/compaction)

The window has not grown in the picture; the material supplied to it has changed. The next guide considers how to manage that working context deliberately.

**A shorter history is not a complete record. Recover consequential facts from their authoritative sources.**

[Topic overview](../README.md) · [Supporting research](research.md)
