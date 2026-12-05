# Build and approve the work graph

**Status:** Draft outline

Establish directional dependencies and approve only justified engineering changes.

### 12.10 · Build a dependency-aware work graph

One access task unlocks a Bronze shortcut, which unlocks a shared Silver transformation and two model-specific Gold products. An unrelated pipeline can proceed in parallel. A backlog can express which work must finish first and which can proceed independently. Use standardized ADO items and directional prerequisite links to form an intended directed acyclic graph of execution work. Keep hierarchy and Related links separate from sequencing edges. Shared work has one canonical item with multiple dependent consumers; detect cycles, missing prerequisites and blocked items.

Draw the graph for two model features and a shared shortcut. Label prerequisite directions, identify eligible tasks, introduce a cycle and find it before approving the plan.

Sequence the work by real dependencies, not simply by feature or backlog order.

### 12.11 · Approve the engineering delta

Every migration feature starts with Validate Legacy Dependencies and Rationalize & Plan Migration. The latter proposes only the implementation stories and tasks justified by the evidence. Planning produces an evidence-backed proposal before new implementation work is authorized. Use the agreed epic, feature, story and task templates to propose outcomes, canonical assets, ownership, acceptance checks, risk and dependencies. Review the smallest complete change with the responsible lead, then create or link approved work. Preserve reuse and no-change decisions; reconcile again if platform or backlog state changes.

Review a mock plan, remove a duplicate task, resolve an access prerequisite and identify an unsupported assumption. Approve the corrected plan before publishing its implementation items in a training board.

Standardize how we plan, not what every migration must build.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
