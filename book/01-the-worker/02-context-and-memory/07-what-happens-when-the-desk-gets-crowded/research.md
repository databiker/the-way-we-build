# Research · What happens when context gets too large?

[Guide 01.24](README.md)

Verified 2026-12-08. Current product documentation is evidence of supported behavior, not a completed local experiment.

## Findings

- **01.24 — Finite context and summaries.** Microsoft, [Understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction), updated 2026-12-02, “Context window and compaction” and “Context, knowledge, and memory”: VS Code condenses older conversation as capacity approaches; details can disappear. Saved files and available history are distinct from request content. Limit: current VS Code documentation; other runtimes differ. No installed VS Code version or live compaction run was tested.
- **01.24 — Selection and information loss.** Anthropic Applied AI team, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#compaction), 2025-09-29, “Compaction” and “Structured note-taking”: shortening history requires choices, and strong reduction can discard consequential detail. This is engineering guidance; its launch-era Claude Code implementation is not taught as current universal behavior.
- **01.24 — Representation varies.** OpenAI, [Compaction](https://developers.openai.com/api/docs/guides/compaction), current “Overview,” “Server-side compaction” and “Standalone compact endpoint”: retained state can be carried in an encrypted opaque item. Thus an illustrated prose summary is one explanatory form. No endpoint configuration, threshold or model limit is prescribed here.
- **01.24 — Contemporary empirical cross-check.** Jiayi Chen et al., [CompAct-Bench](https://arxiv.org/html/2611.25673v1), preprint v1, 2026-11-19, §§2.2, 3.1, 3.5 and Appendix G: a 200-task evaluation uses twelve compactors, fixed executors and matched continuation budgets at a 10% character-retention target. Omission and changes to the status of evidence are distinguished. Limit: benchmark conditions, not a general failure rate; the guide makes no numerical performance claim. This supports retaining the cautious lesson rather than claiming compaction always loses a particular field.

## Teaching decision and limits

Compare removing older messages with replacing history by a summary, while keeping a saved approved project record visibly separate. “Trim” is a descriptive name for removing selected context, not a promised product command. The hypothetical July rule and missing applicability are constructed to make the risk concrete; they are not measured outcomes. Reading a source brings evidence into a later request only when access succeeds. Saving a record, retaining its authority/revision reference and checking applicability are our recommendations. The recovered July rule does not establish August's rule.

## Open questions

None blocks this bounded conceptual explanation. Product-specific retention policies, exact overflow errors, opaque-item internals and measured benefit from our recommended handoff are outside scope. Broad empirical claims about long-context reliability remain out of scope.

## Shared evidence

- [Context engineering vocabulary](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md#working-vocabulary-and-evidence)
