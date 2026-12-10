# Agent? Agent? Agent?

If you save three agent files and start one review, how many agents are working?

![A reviewer profile loads into a coding system. Two runs use that profile at separate desks. One has found a missing login test while the other is still checking exports.](agent-agent-agent.png)

**One review is running**, unless the system starts additional work. The word *agent* can point to three different things. Here’s how to tell which one someone means.

| When someone says… | Ask to see… | What you can learn |
| --- | --- | --- |
| “I wrote an agent.” | The **profile** | Which instructions and tools the author selected. The card in the drawing summarizes these settings in plain English. |
| “I use a coding agent.” | The **system** | How the model proposes actions, how the surrounding software checks access and calls tools, and how results reach the model. |
| “Two agents reviewed this.” | The **runs** | Which tasks actually started, what each reviewer saw and what each returned. |

## Did a second reviewer actually check the work?

Look for a second task launch and follow its activity through to a result. A single run can switch roles, call the model many times and search several files. Even two searches happening at once could come from one reviewer.

In the picture, the login reviewer has evidence of a missing test. The export reviewer is still looking. If you need both checks before merging, wait for the export finding. A launch record alone tells you only that the review started.

Separate runs can keep long searches out of the main conversation. The trade-off is that a summary can omit the evidence you need. Ask each reviewer to return the file, the behavior it checked and any gaps. Two runs can still share files, assumptions and blind spots.

## Sources and further reading

- [GitHub’s custom agents guide](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents) explains how a Markdown profile stores a custom agent’s instructions and tool choices.
- [Simon Willison’s practitioner definition](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/) emphasizes the tool loop. [Anthropic’s architecture guide](https://www.anthropic.com/research/building-effective-agents) asks who decides the next step. A fixed workflow can call tools too.
- [Claude Code’s subagent documentation](https://code.claude.com/docs/en/sub-agents) describes delegation into a separate context and the result returned to the parent. The two desks illustrate that pattern. Other systems can share context.
- [Measuring Agents in Production](https://arxiv.org/abs/2512.04123) reports that 68% of surveyed production agents take at most ten steps before human intervention. Even a short, supervised run can involve model-directed decisions.
