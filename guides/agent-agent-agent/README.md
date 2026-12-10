# Agent? Agent? Agent?

![A cutaway shows the system inside the robot. A single reviewer profile then branches to three desks, where the same kind of robot reviews changes A, B and C.](agent-agent-agent.png)

**How many agents do you see?** One is a good answer. So is three. Listen to the verb.

## “We built an agent.”

The team built a **system**. Follow the blue arrow from the inspection press back to the clockwork brain. The model requests a tool, the harness checks and runs the request, and the model gets the result. What it learns can change what it tries next. [Anthropic describes this feedback loop](https://www.anthropic.com/engineering/building-effective-agents) as the heart of an agent.

## “I wrote an agent.”

Here the author wrote a **profile**. In [GitHub Copilot](https://docs.github.com/en/copilot/reference/custom-agents-configuration), a file like `reviewer.agent.md` can tell the reviewer to cite evidence and limit its tools to reading and searching. The file can sit unused for months. How many reviews has it performed just by existing? Zero.

## “I started three agents.”

Someone started three **runs** using the same reviewer profile. Each desk has a different change to inspect. The reviewer at desk B might search six files before reaching a conclusion. Those six searches still belong to one review.

You can see the distinction directly in the OpenAI Agents SDK. You [define an agent](https://openai.github.io/openai-agents-python/agents/) and then [ask a runner to execute it](https://openai.github.io/openai-agents-python/running_agents/). You can reuse the definition.

## What if one agent asks another for help?

Suppose you launch all three reviews yourself. Now imagine a lead agent delegates those same reviews and collects the findings. In [VS Code](https://code.visualstudio.com/docs/copilot/agents/subagents), those reviewers are **subagents** working in their own contexts. The second arrangement adds a lead run. The reviewer profile can stay exactly the same.

A **skill** is the manual any of the reviewers can consult. Opening the manual leaves the number of workers unchanged.

Next time someone says “we need another agent,” ask **what would the extra one do?** If another change needs reviewing, start another run. If the reviewer needs different standing instructions or tools, consider another profile. If the system cannot reach the evidence at all, investigate its tools and permissions first.

## Keep exploring

- [What Makes a Good Agent?](../what-makes-a-good-agent/) follows the system through a failed tool call.
- [What Makes a Good Custom Agent?](../what-makes-a-good-custom-agent/) asks when a profile earns its place.
- [What Makes a Good Skill?](../what-makes-a-good-skill/) looks at the manual the reviewers share.
