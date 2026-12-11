# Anatomy of an Agent

![A model asks to read a file header. The harness checks permission, a tool returns the header, and the model uses it to decide whether to continue.](anatomy-of-an-agent.png)

Suppose you ask an assistant whether a new file can join your customer table using `customer_id`. The answer depends on what is actually in the file. In this worked example the tool returns two column names, `order_id` and `amount`. That is enough evidence to pause: the file lacks the requested join column. Finding a column with the right name would be only the first check for a successful join.

The **model** decides what to say or which tool to request. **Context** is what it can use for that decision, including your goal and the observations supplied so far. The **harness** is the software running the session: it applies permission rules, sends an allowed request to a tool, and carries its result into the next model call. The **tool** interacts with the actual workspace. The returned header is the point where this particular answer becomes grounded in the file.

In a Copilot session, inspect the tool call and its result. Which file did it read, what came back, and does the answer follow from that evidence? If access failed, the header is still unknown.

## How does an LLM become an agent?

![The same model first answers alone, then requests a report-status tool through a harness and uses its returned status in a second model call.](anatomy-of-an-agent-webcomic.png)

Keep the question and model fixed. With only “Is the report ready?” the model has no observation of the report. In the agent system, the harness describes an available status tool. The model requests the read, the harness checks permission, and the tool returns the current status. The harness includes that observation in the next model call. Now the model has evidence to answer, can choose another action, or can ask for help. The running system is the agent.

## Sources

- [VS Code: Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- [VS Code: Understand tools in AI agents](https://code.visualstudio.com/docs/agents/concepts/tools)
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
