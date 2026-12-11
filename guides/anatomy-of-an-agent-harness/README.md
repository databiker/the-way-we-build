# Anatomy of an Agent Harness

Why can the same model suggest a change in one environment and carry it through to a tested patch in another? Look inside the apron.

![A robot opens its apron to reveal model routing, context assembly, state and memory, control flow, tracing, extensions, tool registration, permissions, sandboxing and recovery. Below, a skill loader, tool runner and verification hook meet their project counterparts.](anatomy-of-an-agent-harness-architecture.png)

The **harness** is the software around the model that coordinates a run. The apron shows one possible design. A small harness might use a single model and keep state only until the run ends. A larger one might delegate execution to a separate sandbox service.

## Read across the apron

**What can the model see?** A skill loader can advertise a skill by name and description. When the skill becomes relevant, the harness can fetch its full instructions and make room for them in the next request. A file can sit in the project for months without the model ever seeing its contents.

**What can the agent do?** The registry connects a tool name to code. Policy decides whether a particular call may proceed. The sandbox limits what the running code can reach. Even an approved test run can fail if a dependency is outside the sandbox.

**What happens after an interruption?** A checkpoint records where to resume. A trace helps explain which calls ran and how long they took. If a write succeeded just before the connection dropped, the checkpoint may lag behind the file. Inspect the file before repeating the write.

## Who controls the harness?

![GitHub maintains the Copilot cloud agent runtime behind glass. A panel connects it to skills, a test script and a tool server on the team's workbench.](anatomy-of-an-agent-harness-ownership.png)

GitHub is the provider. The harness is the software GitHub maintains to run Copilot cloud agent. Your workshop includes the instructions, tools and tests you connect to it. The panel shows where your team can change the agent’s behavior through interfaces GitHub exposes.

- **Skills.** You write the description and steps in the same `SKILL.md` file. The description helps Copilot decide when to load the steps.
- **Hooks.** GitHub defines when `postToolUse` fires. You choose a command to run at that point and write the check. A tool can finish while the overall task is still underway.
- **Model Context Protocol (MCP).** GitHub supplies the client. A repository administrator can connect an existing server or one your team builds and select which tools to expose.

Suppose a check misses a broken link. Your team can change the script that checks links. If you need an event the runtime doesn’t expose, editing the script won’t create that event.

### How do you know a change helped?

A project check tells you about one result. To evaluate the harness itself, run the same tasks with two configurations, hold the model fixed and compare the resulting files and test outcomes. Use traces to investigate why they differ.

## A closer look at one tool call

A model can describe a perfect edit and leave the file untouched. What turns that suggestion into a change?

![An apron represents the harness. Six callouts explain its parts. Below, a file edit travels from the model through a permission check to a tool and back.](anatomy-of-an-agent-harness.png)

**[Illustrated close-up · Follow call #7](call-7/README.md)** — See what the harness saves during approval and why a timeout can make a second edit risky.

## Follow the edit

The **harness** is the software that runs the loop between the model and its tools. In the illustration, the whole robot is the agent, the clockwork brain is the model, and the leather apron is the harness.

Before calling the model, the harness puts together the instructions, task and relevant results. It also describes the available tools and the inputs each accepts. That distinction matters. **Seeing an edit tool in the catalog tells the model how to ask. Permission determines whether the request can go ahead.**

When the model requests an edit, the harness checks the rules. It may block the call, pause for approval or send it to the edit tool. Even an allowed edit can fail. The text the model wanted to replace might have changed since it last read the file.

The harness records the outcome in the session and includes the result in the next model request. Now the model can ask to read the file again, try a revised edit or explain what happened. A final answer can end the loop. A configured step limit can also stop it with work unfinished.

## Where did the edit stop?

| What the run shows | What to check |
| --- | --- |
| A proposed change with no tool call | Did the model receive an edit tool, and did it request one? |
| A blocked call | Which permission rule applied? Is approval pending? |
| An edit that ran but found no match | Read the current file and compare it with the text the tool expected. |
| A successful edit | Inspect the diff. Did the intended lines change, and do the relevant tests pass? |

A tool result tells you what the tool reports doing. The diff shows what changed. Tests help you judge whether the change works.

## Sources

- GitHub documents [skill discovery](https://docs.github.com/en/copilot/reference/customization-cheat-sheet), [hook events](https://docs.github.com/en/copilot/concepts/customizations/hooks) and [MCP server configuration](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) for the ownership illustration.

- [OpenAI, *Unrolling the Codex agent loop*](https://openai.com/index/unrolling-the-codex-agent-loop/) explains how the harness builds a request and feeds tool outputs back to the model.
- [Anthropic, *How Claude Code works*](https://code.claude.com/docs/en/how-claude-code-works) describes how tools, permissions and session context shape what an agent can do.

- [LangChain, *Agents*](https://docs.langchain.com/oss/python/langchain/agents) covers model selection, middleware and tool execution.
- [LangChain, *Deep Agents*](https://docs.langchain.com/oss/python/deepagents/overview) describes planning, delegation and context management.
- [LangGraph, *Persistence*](https://docs.langchain.com/oss/python/langgraph/persistence) distinguishes checkpoints from cross-session storage.
- [Claude Code, *Hooks reference*](https://code.claude.com/docs/en/hooks) documents lifecycle events and project-defined checks.
- [OpenAI Agents SDK, *Tracing*](https://openai.github.io/openai-agents-python/tracing/) explains how a trace groups events from one run.
- [Anthropic, *Demystifying evals for AI agents*](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) distinguishes the agent harness from the system used to evaluate it.
