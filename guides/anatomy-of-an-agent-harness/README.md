# Anatomy of an Agent Harness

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

- [OpenAI, *Unrolling the Codex agent loop*](https://openai.com/index/unrolling-the-codex-agent-loop/) explains how the harness builds a request and feeds tool outputs back to the model.
- [Anthropic, *How Claude Code works*](https://code.claude.com/docs/en/how-claude-code-works) describes how tools, permissions and session context shape what an agent can do.
