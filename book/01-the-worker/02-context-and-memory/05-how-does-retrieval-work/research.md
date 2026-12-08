# Research · How does retrieval work?

[Guide 01.22](README.md)

## Verified findings

- **Discovery and reading.** VS Code documents filename/glob, text, grep, semantic and file-read tools. Semantic search needs an available index; discovery can miss files. An index locates snippets rather than including the entire workspace in every request. Source: Microsoft, [How Copilot understands your workspace](https://code.visualstudio.com/docs/agents/reference/workspace-context), “Search and read tools” and “Semantic search”; opened 2026-12-08. Applicability: current VS Code Copilot documentation, subject to harness, settings, exclusions and index availability. No universal product behavior or retrieval success rate is claimed.
- **On-demand retrieval.** Paths and other identifiers can guide tools to load information at runtime. Source: Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search), 2025-09-29, “Context retrieval and agentic search,” paragraphs beginning “Rather than pre-processing…” and “Letting agents navigate…”; opened 2026-12-08. This engineering account supports the mechanism, not a measured guarantee of correctness or superiority.
- **Output to context.** Tool results can inform subsequent model requests. Source: Microsoft, [Understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context), “How VS Code assembles context”; opened 2026-12-08. Source availability is distinct from inclusion in a request.

## Local example and boundaries

The synthetic records in [source/project-records](source/project-records/) continue guide 01.05's July approval example. Filename search returns both rule revisions; exact case-sensitive phrase search returns approvals.md; reading approvals.md and churn-r2.md returns the approval basis and selected rule. Commands were executed on 2026-12-08. This is a reproducible shell trace, not an observed agent run or semantic-search experiment. No semantic index is provided. No complete churn calculation is taught.

The authority check is our engineering recommendation: verify the source, revision and requested applicability. Search rank, meaning similarity, recency and filenames alone do not establish an organizational decision. In the invented example, the explicit approval provides that basis. No empirical claim about model adherence is needed.

## Scope and open questions

The explanation has sufficient evidence for retrieval by search and source reading. Embedding mathematics, retrieval-system implementation, product configuration and full tool-call mechanics wait for other guides. No performance benchmark or live service exercise was attempted. [Shared context vocabulary](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md#working-vocabulary-and-evidence) remains available; this guide does not change its claims.
