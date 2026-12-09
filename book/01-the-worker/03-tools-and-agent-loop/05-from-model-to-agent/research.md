# Research · From model to agent

[Guide 01.08](README.md)

## Question and answer

What changes when a model becomes part of an agent? A runtime connects model decisions to tool execution and returns observations as context, allowing further calls, questions or a final response. The feedback path is the new concept; a single tool result was covered in [01.28](../04-what-does-the-worker-learn-from-a-tool-result/research.md).

## Verified findings · 01.08

- **Agent loop.** Microsoft, [Understand AI agents](https://code.visualstudio.com/docs/agents/concepts/agents), sections “How the concepts fit together,” “Agent loop” and “Stay in control,” opened 2026-12-08. Tool results return as context, the next action depends on progress, and people review changes and validation. The guide's think–act–observe–adapt wording is our teaching summary, not a claim that private reasoning is exposed or that every task follows a fixed number of stages. This is operational documentation for VS Code agents, not measured evidence of reliability across all agents.
- **Runtime responsibilities.** Microsoft, [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), “Follow a turn through an agent harness,” steps 1–5; page dated 2026-12-02, opened 2026-12-08. The harness prepares context/tool definitions, applies permissions, routes calls, captures results and returns them to the model. The model may request another tool, ask for input or finish. We use only the documented responsibility split; specific interfaces, hosting choices and product availability are outside this guide.
- **Call versus execution.** OpenAI, [Function calling](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow), “The tool calling flow,” five steps; opened 2026-12-08. The model returns a call; application-side code executes it; another request carries tool output and can produce more calls. This source corroborates the separation beyond the VS Code example. The guide does not require an API account or teach API syntax.

## Teaching design and limits

The name-display repair is constructed, not recorded. A failed first edit motivates a changed next action without teaching code syntax. Grouped table rows do not imply read/edit/check are one tool call. The two successful name cases are invented expected observations and establish only those cases within the example. No code, model task or Copilot session was executed for this guide; no performance claim is made.

The person, routing tray and tools in the picture are teaching symbols. The return path denotes context for the current work, not a model-weight update. The permission gate does not claim every call requires a human click. Model/runtime/tools, feedback and the basic ask/finish alternatives are in scope. Detailed planning, stopping criteria, autonomy settings and subagents belong to subsequent guides. No material evidence gap remains for this bounded explanation.
