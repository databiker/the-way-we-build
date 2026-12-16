# [What is a harness extension point?](https://github.com/databiker/the-way-we-build/issues/558)

Between a model asking to read `input.md` and a program opening the file, the software coordinating the run can call a check we supply. That software is the **harness**. An **extension point** is a supported way to change its behavior. The harness defines what we can supply, when it uses it and which decisions it lets us change.

Supplying that check **extends** the harness. The original program still runs the [agent loop](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses), preparing model requests, coordinating tool calls and returning results. When another program takes over that loop, we’ve **replaced** the harness, even if we keep the same model and tools.

The [VS Code customization guide](https://code.visualstudio.com/docs/agents/concepts/customization) distinguishes several choices. Configuration can restrict the tools available to an agent. A tool adds an operation the model can request. A context resource such as `AGENTS.md` supplies guidance the model may overlook. A plugin can package several customizations together.

The harness itself triggers a **hook** at a defined event. As of December 15, 2026, Copilot’s [`preToolUse` command hook](https://code.visualstudio.com/docs/agent-customization/hooks) receives `toolName` and `toolArgs` before execution and can return `{"permissionDecision":"deny"}`. A [timeout](https://docs.github.com/en/copilot/reference/hooks-reference) leaves the decision to ordinary permissions. Enforce essential access restrictions there.

**Proposed check.** Use an otherwise permitted test reader that logs each invocation. In two fresh sessions, confirm the hook sees the same read request. Return `{}` first, then the denial above. Expect a reader log entry only in the first session. Without a matching request in both, silence proves little.
