# Research · What is another agent or subagent?

[Guide 01.31](README.md) · Work order #80 · Parent #196

Verified 2026-12-08 by opening the original sources below. This guide teaches a bounded delegation pattern, not setup instructions for a particular product.

## 01.31 — A separate investigation and a returned result

**Finding:** A subagent can perform focused work in its own model context and return a summary to the main conversation. Claude Code documents this separation, tool restrictions and its costs. Non-fork subagents receive a task message rather than the conversation history; forks are an explicit exception. Context inheritance therefore needs checking rather than assuming a universal empty starting context.

**Evidence:** Anthropic, [Create custom subagents](https://code.claude.com/docs/en/sub-agents), current unversioned documentation; introductory paragraphs, “Choose between subagents and main conversation”, and “What loads at startup”. Verified 2026-12-08. Product details can change; no claim here about universal inheritance, model choice or tool permissions.

## 01.31 — Delegation can be exposed through a tool

**Finding:** The OpenAI Agents SDK supports agents as tools: the manager retains control while a nested agent performs a task. Its state options configure nested history; parent conversation state is not automatically inherited. This is distinct from a handoff that makes a specialist the active agent.

**Evidence:** OpenAI, [Tools — Agents as tools and Customizing tool-agents](https://openai.github.io/openai-agents-python/tools/#agents-as-tools), and [Agent orchestration — Core SDK patterns](https://openai.github.io/openai-agents-python/multi_agent/#core-sdk-patterns), current unversioned SDK documentation, verified 2026-12-08. No SDK execution performed. These support one implementation pattern, not a product-neutral API guarantee.

## 01.31 — Model context and shared environment are different

**Finding:** The SDK distinguishes local application state from what the model sees. Nested agent-as-tool runs do not receive an isolated copy of app state by default. Separate model contexts do not establish separate files, credentials or permissions.

**Evidence:** OpenAI, [Context management — Local context](https://openai.github.io/openai-agents-python/context/#local-context), especially the note on nested `Agent.as_tool()` runs. Verified 2026-12-08. Workspace isolation must be established in the chosen runtime; this guide does not configure it.

## 01.31 — Useful boundaries and costs

**Finding:** Anthropic's production case study describes lead agents assigning objectives, output formats, tools/sources and boundaries, then synthesizing results. It also reports duplication, coordination difficulties and token costs. These observations motivate a clear assignment and verification; they do not establish a current universal speed or accuracy gain.

**Evidence:** Anthropic Engineering, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), 2025-06-13, “Benefits”, “Architecture overview”, and “Teach the orchestrator how to delegate”. Opened 2026-12-08. Historical case study using Claude Opus 4 and Sonnet 4; no performance figures generalized to current models.

## Proposed teaching example and limits

The document search, file names, line locators and replies in the guide are constructed. No agent session or multi-agent benchmark was executed. Returning evidence and unknowns, checking the cited passage and preferring a direct read for a tiny task are our recommended practices. The illustration uses two paper work areas for two model contexts; it does not depict separate computers or access-control boundaries. No material factual question remains open for this bounded explanation; runtime setup and operational validation remain outside scope.
