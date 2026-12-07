# Build a dependency-aware work graph

**Guide ID:** 12.10

**Status:** Draft outline

Establish directional dependencies and approve only justified engineering changes.

One access task unlocks a Bronze shortcut, which unlocks a shared Silver transformation and two model-specific Gold products. An unrelated pipeline can proceed in parallel. A backlog can express which work must finish first and which can proceed independently. Use standardized ADO items and directional prerequisite links to form an intended directed acyclic graph of execution work. Keep hierarchy and Related links separate from sequencing edges. Shared work has one canonical item with multiple dependent consumers; detect cycles, missing prerequisites and blocked items.

Draw the graph for two model features and a shared shortcut. Label prerequisite directions, identify eligible tasks, introduce a cycle and find it before approving the plan.

Sequence the work by real dependencies, not simply by feature or backlog order.

[Topic overview](README.md) · [Agent engineering research](../../03-the-workshop/07-harness-engineering/research/11.05-design-the-harness.md)
