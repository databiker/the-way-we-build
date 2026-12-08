# Research · What context does a model need?

[Guide 01.05](README.md)

Research verified 2026-12-08 for work order #65. Authoring evidence; no live model experiment or product exercise was run.

## Findings

- **01.05 — Select sufficient task context.** Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), 2025-09-29, “The anatomy of effective context” and “Context retrieval and agentic search.” Opened the actual source on 2026-12-08. It recommends clear behavioral guidance and informative, focused context; minimal need not mean short. Paths and other identifiers can support loading material on demand. This is engineering guidance, not a controlled result about the present example. The guide makes no empirical claim that adding context universally helps or hurts.
- **01.05 — Discovery differs from inclusion.** Microsoft, [How Copilot understands your workspace](https://code.visualstudio.com/docs/agents/reference/workspace-context), “Search and read tools,” opened 2026-12-08. Workspace tools can search and read relevant material; the index does not inject the entire repository, and relevant files may be missed. Applicability: current documented VS Code Copilot behavior, dependent on harness, tools, indexing and exclusions. This guide does not promise that a named file will be found or followed.
- **01.05 — Active input differs from stored knowledge.** Microsoft, [Understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory), “Context, knowledge, and memory” and “How VS Code assembles context,” opened 2026-12-08. Current request input differs from model training and saved material; later requests need information supplied or retrieved again. The folio is a teaching selection, not a complete serialized prompt or universal message order.

## Proposed teaching example and limits

The July question, `churn-r1.md` (60 days inactive, superseded), `churn-r2.md` (30 days inactive, approved for July), `sales.md` (regional totals), and Data team approval are synthetic. No repository assets, company approval or agent outcome are asserted. They establish the example's expected source choice independently of any model answer.

Relevance, authority and sufficiency are our engineering criteria: match task scope; inspect provenance, approval and effective period; retain enough evidence to support the desired result. A newest filename or timestamp alone does not prove applicability. Comparing revisions needs both sources; a rate calculation needs more than the abbreviated rule. Missing or conflicting approval should remain an explicit uncertainty. These are recommendations illustrated by supplied facts, not a measured performance claim.

The guide answers selection needs; search mechanics belong to 01.22, budget accounting to 01.23, memory and fresh-session behavior later. Shared historical empirical research remains background and is not used to establish current model performance.

## Shared background

- [From the file drawer to the desk](../01-the-size-of-the-desk/research.md)
