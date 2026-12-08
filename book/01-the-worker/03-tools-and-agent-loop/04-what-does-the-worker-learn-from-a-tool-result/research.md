# Research · What does the worker learn from a tool result?

[Guide 01.28](README.md)

## Answer and scope

The result becomes context the model can use to interpret an observation, notice an error or recognize missing evidence. Operation completion and meeting the user's requirement are separate questions. The small word-count comparison is our constructed teaching example, not empirical performance evidence or a product transcript.

## Verified foundations · 2026-12-08

- **Return path — 01.28.** Microsoft's [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), “Follow a turn through an agent harness,” steps 3–5: the harness captures tool results, returns them to the model and tracks the session. Opened and read 2026-12-08. Applies to the documented VS Code harness workflow; exact context packaging and presentation vary. Supports the guide's runtime definition and current-task use of “learns.”
- **Output and error — 01.28.** [MCP Tools specification, revision 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool-result), “Tool Result,” “Structured Content” and “Error Handling.” Opened and read 2026-12-08. Results can carry text and structured values; execution errors use `isError: true`, while protocol errors use JSON-RPC errors. Error details can support correction. This does not establish that every runtime exposes every error or that any tool output is true. Our `success` and `words` fields are explicitly illustrative, not MCP fields.
- **Inspectable output — 01.28.** Microsoft's [Use tools with agents](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results), introductory numbered step 3 and “Review tool calls and results.” Opened and read 2026-12-08. Copilot sessions support expanding calls to inspect their inputs and output. The guide makes no screenshot claim and does not depend on experimental grouping settings.

## Teaching choices and limits

- `42 > 30` proves only that the reported count exceeds the chosen limit. Checking the target, version and counting convention is our engineering recommendation, not a claim that a success marker validates those properties.
- An error can identify a failed attempt without measuring the desired property. Missing output is ambiguous until the completion state and tool contract are inspected. In particular, missing count is not equivalent to zero, and silent completion can be valid for some operations.
- The 28-word counterfactual is a proposed reading exercise, not an executed experiment. There is no runnable fixture, API contract or live agent demonstration in this concept guide. No unresolved technical claim is required for the explanation.

## Shared evidence

- [The agent loop](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md#working-vocabulary-and-evidence)
- [Tools, memory, identity](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md#cross-cutting-foundations)
