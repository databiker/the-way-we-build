# What Makes a Good Custom Agent?

![A Chief of Staff badge sits beside a Copilot profile. Two agents share a briefing manual, but only one desk has a pen for editing files.](what-makes-a-good-custom-agent.png)

**If you took away the job title, could a teammate still tell when to choose this agent?**

“Chief of Staff” could mean preparing a brief, assigning work or sending updates. Those jobs require different tools and different decisions. Start with one promise a teammate can rely on. In this example the agent reads project notes and returns a draft while leaving the project untouched.

## What changes when you select it?

A [custom agent profile](https://code.visualstudio.com/docs/copilot/customization/custom-agents) configures how Copilot works on a task. Saving a file doesn't launch a second worker. [Delegating to a subagent](https://code.visualstudio.com/docs/copilot/agents/subagents) is a separate choice about running work in its own context.

Here’s an illustrative VS Code Copilot profile for `.github/agents/chief-of-staff.agent.md`. The picture highlights the fields. This is the file syntax.

```markdown
---
name: Chief of Staff
description: Prepare a decision brief from project notes when someone needs to resolve blockers. Use for drafts only.
tools: [read, search]
---

Return a draft in chat. Cite the source for each blocker.
If the notes disagree, show both accounts. Flag missing owners.
Distinguish recommendations from decisions already made.
Stop before changing project records or contacting anyone.
```

The description helps someone choose the profile. The body guides judgment. The tool list changes what the agent can actually call. In [GitHub Copilot’s configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration), omitting `tools` makes all available tools eligible by default. Here the list leaves out editing and shell execution. Check the tools exposed in your client. Repository access and service permissions still apply.

## What belongs in the skill?

Suppose both a project lead and a reviewer need to produce the same brief. Their shared [skill](https://code.visualstudio.com/docs/copilot/customization/agent-skills) can explain how to compare dated notes, link evidence and format the decision request. Maintain that procedure in one place.

A reviewer may need it while investigating a change. The Chief of Staff may need it while summarizing a week of work. Both can use the manual. Only one needs to spend the entire session in a draft-only role.

If all you want is the brief format, start with the skill. If you repeatedly need to switch into a mode where project files stay untouched, a selectable read-only profile gives you something concrete.

## Does the profile earn its place?

Try a set of notes where an old blocker was resolved, a new blocker has no owner and two sources disagree. Keep the model, notes, prompt and skill fixed. Start each trial in a fresh session.

| Trial | What you learn |
| --- | --- |
| General agent with the skill | How well the shared method works on its own |
| Same tools, plus the profile instructions | Whether the instructions improve the brief |
| Same instructions, with only read and search | Whether the tool limits preserve quality while removing ways to change files |

Repeat each trial in a disposable workspace. Count missed blockers, invented owners and unsupported claims. Inspect the available tools, attempted actions and actual file changes separately. An agent that chose to leave a file alone once may still have the ability to edit it.

This adapts the [Agent Skills evaluation method](https://agentskills.io/skill-creation/evaluating-skills). These are proposed tests, not measured results.

[Related guide · What Makes a Good Agent?](../what-makes-a-good-agent/) covers the whole system that runs the work.
