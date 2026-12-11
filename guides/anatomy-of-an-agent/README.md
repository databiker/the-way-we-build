# Anatomy of an Agent

![A model asks to read a file header. The harness checks permission, a tool returns the header, and the model uses it to decide whether to continue.](anatomy-of-an-agent.png)

Suppose you ask an assistant whether a new file can join your customer table using `customer_id`. The answer depends on what is actually in the file. In this worked example the tool returns two column names, `order_id` and `amount`. That is enough evidence to pause: the file lacks the requested join column. Finding a column with the right name would be only the first check for a successful join.

The **model** decides what to say or which tool to request. **Context** is what it can use for that decision, including your goal and the observations supplied so far. The **harness** is the software running the session: it applies permission rules, sends an allowed request to a tool, and carries its result into the next model call. The **tool** interacts with the actual workspace. The returned header is the point where this particular answer becomes grounded in the file.

In a Copilot session, inspect the tool call and its result. Which file did it read, what came back, and does the answer follow from that evidence? If access failed, the header is still unknown.

## The same file check as a webcomic

![The robot requests a file header, gets permission, reads order_id and amount, then pauses because customer_id is missing. The owl points to the returned header.](anatomy-of-an-agent-webcomic.png)

The overview names the parts so you can look them up. In the comic, follow the slip from the robot’s hand to the permission stamp and compare the returned header with the work order. Context is visible in those two pieces of paper, though the comic leaves the term implicit.

## Sources

- [VS Code: Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- [VS Code: Understand tools in AI agents](https://code.visualstudio.com/docs/agents/concepts/tools)
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
