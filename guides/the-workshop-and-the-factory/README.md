# The Workshop and the Factory

A work order asks for a shortcut to the Orders table. What if someone has already built it? The worker can take a shorter route through the same factory.

![A close-up of the build workshop opens onto a factory containing discovery, planning, build and validation rooms. A new shortcut visits all four. An existing shortcut can go from discovery to validation.](the-workshop-and-the-factory.png)

**A workshop** equips a worker for a particular job. Look for the green desk in the lower-left room. The worker has the plans, tools and project rules needed to make a change.

**A factory** connects specialized workshops so they can deliver an outcome together. The rooms share a work order. Each passes along something the next room can use. One agent can do the work in several rooms.

**A workflow** is the route through the factory. What the worker discovers determines where the order goes next.

## Follow the Orders request

| Workshop | Question | What leaves the room |
| --- | --- | --- |
| Discovery | Does a shortcut already point to the requested table, even under another name? | The matching definition or a record of what was searched. |
| Planning | If a new shortcut is needed, where does it belong and what access does it require? | A target, destination and list of prerequisites. |
| Build | What needs to change? | A proposed shortcut definition ready for review. |
| Validation | Does the existing or proposed definition meet the request? | Evidence of a match or a specific problem to resolve. |

If an existing shortcut checks out, return its location. If the team needs a new one, pass the proposed change and validation results to the reviewer. If access prevents discovery, pause and identify the missing permission. An incomplete search leaves the question open.

## Where would you fix a mistake?

Suppose a duplicate slips through. If the search only compared names, improve the discovery workshop so it checks targets too. If discovery found the match but the order went to Build anyway, fix the routing decision. The same symptom can point to two different repairs.

[Follow a work order through the agent loop.](../what-happens-after-i-give-an-ai-agent-a-work-order/README.md)

## Further reading

Workshop and factory are the book’s metaphors. These sources describe the mechanisms behind them.

- [Anthropic on building effective agents](https://www.anthropic.com/research/building-effective-agents) explains how workflows can coordinate model calls and tools.
- [GitHub Actions workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) explains how events trigger jobs.
