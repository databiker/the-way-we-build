# Anatomy of an Agent

![A model asks to read a file header. The harness checks permission, a tool returns the header, and the model uses it to decide whether to continue.](anatomy-of-an-agent.png)

Suppose you ask an assistant whether a new file can join your customer table using `customer_id`. The answer depends on what is actually in the file. In this worked example the tool returns two column names, `order_id` and `amount`. That is enough evidence to pause: the file lacks the requested join column. Finding a column with the right name would be only the first check for a successful join.

The **model** decides what to say or which tool to request. **Context** is what it can use for that decision, including your goal and the observations supplied so far. The **harness** is the software running the session: it applies permission rules, sends an allowed request to a tool, and carries its result into the next model call. The **tool** interacts with the actual workspace. The returned header is the point where this particular answer becomes grounded in the file.

In a Copilot session, inspect the tool call and its result. Which file did it read, what came back, and does the answer follow from that evidence? If access failed, the header is still unknown.

## How does an LLM become an agent?

![The clockwork brain sits under the worker’s cap. The Copilot harness offers built-in tools and routes an added report-status request to a team service.](anatomy-of-an-agent-webcomic.png)

In Copilot the runtime already assembles context, tracks the session, applies approval rules, routes tool calls and returns observations to the next model call. Built-in tools can read files or search code. An enabled external tool gives the same model another operation to request. In this example a team connects a report service via the Model Context Protocol (MCP). Its tool describes the lookup and its report ID input. The harness routes an allowed request; the service checks access and supplies the actual status. Only then does the next model call receive “R7 · draft.”

## Sources

- [VS Code: Add and use MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

- [VS Code: Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- [VS Code: Understand tools in AI agents](https://code.visualstudio.com/docs/agents/concepts/tools)
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
