# Research · What does a tool call look like?

[Guide 01.26](README.md)

## Evidence

Verified 2026-12-08 by opening the sources and inspecting the named sections. Scope: tool-call anatomy and request/execution/result separation, with a constructed read-only file example. No model performance claim or live-run outcome is made.

- **Name and structured inputs.** A named tool accepts inputs described by its schema. MCP's versioned specification shows `tools/call`, with `params.name` and `params.arguments`, then a distinct result. Source: Model Context Protocol contributors, [Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools), revision 2025-11-25, “Calling Tools”; “Data Types → Tool” defines `inputSchema`. Limit: MCP is one protocol, not every tool's format; the guide's `read_file` is illustrative.
- **Request/execution boundary.** Microsoft, [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), updated 2026-12-02, “Follow a turn through an agent harness,” steps 2–4. The model returns a response or tool request; harness applies permission/approval rules, routes execution, captures the result and returns it to the model. Limit: implementation and deployment vary; the pictured gear and reader are teaching symbols, not physical components or a product UI.
- **Call/result correlation and format variation.** OpenAI, [Function calling](https://developers.openai.com/api/docs/guides/function-calling#handling-function-calls), live documentation, “Handling function calls,” sample response and “Execute function calls and append results.” A function-call item has `call_id`, `name` and JSON-encoded `arguments`; application code executes it and submits `function_call_output` bearing the same `call_id`. “The tool calling flow” supplies the five-step mechanism. Limit: guide JSON intentionally omits API envelopes and shows arguments as a readable object. It is not claimed as a directly executable OpenAI payload; other protocols name correlation differently.
- **Results and failure.** MCP [Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool-result), same revision, “Tool Result” and “Error Handling.” Results support multiple content types, optional structured output, and tool errors via `isError`; protocol failures are distinguished from tool execution errors. Limit: the guide only introduces the possibility of failed reads and text output, leaving detailed interpretation to the following result guide.

## Editorial application and local observations

The accepted prerequisite 01.07 in PR #200 (`f9c4ea08426626a4a8b070fe64b08bd1717f365f`) uses `meeting.txt` and “Tuesday, 10:00.” Reuse those as a constructed trace to zoom into the call without adding domain vocabulary. New `read_file`, `path`, `c1` and JSON are teaching choices, not harvested API names or a transcript. The brief records these limits and original-oracle provenance.

The `agenda.txt` question is a reading exercise with a logically expected answer, not a claimed experiment. No learner environment, account, API call or installation is required. No live agent session or file-reading implementation was executed for this guide. Structural checks establish repository consistency, not tool reliability or learner outcomes. Independent visual/editorial acceptance remains pending.
