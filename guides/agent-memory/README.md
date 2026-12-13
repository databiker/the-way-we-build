# How agent memory works

![A saved note says to fix an import and keep accepting blank dates. The app summarizes it. Only the instruction to fix the import reaches the model’s desk. Below, three symbols distinguish task progress, default preferences and lessons that depend on assumptions.](agent-memory.png)

The app can bring past experience into a new request without retraining the model. If an agent overlooks a correction, compare the saved record with the input for that particular decision. If the correction arrived intact, look at how the agent interpreted it and what action followed.

A task ends when it is completed or canceled. A preference can outlast many tasks. A lesson can become misleading the moment the conditions behind it change.

[Read the full explanation of agent memory](../../experiments/agent-memory/C.md)

## Sources

- Pi documents [how it summarizes older history](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md) and [how it saves sessions](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sessions.md). The blank-date omission illustrates a possible failure.
- [ExpeL](https://arxiv.org/html/2308.10144v3) describes how agents can draw on earlier attempts without updating the acting model’s weights.
- [Experience Rot](https://arxiv.org/html/2611.20922v1) examines what happens when previously useful experience becomes outdated.

The three lifetime suggestions are rules of thumb for deciding when to apply a memory. They do not specify when stored records must be deleted.
