# Chapter 14 · The planning factory

**Draft lesson outline.** The reader has structured discovery evidence rather than a guessed list of work. Combine it with deployed Fabric state, repository definitions, existing ADO work, architecture standards and verified shared-identity access. Find commonality and classify what to reuse, link, extend, refactor or create. Turn the justified delta into a proposed dependency-aware work graph, then review and publish approved work using the agreed ADO templates.

**Learner's question:** Given the discovered requirements and the current platform, what work is actually needed and in what order?

### 12.07 · The planning factory

**Teaching point:** Planning determines the smallest justified engineering change from evidence and current state.

**Definition:** Reconcile discovery artifacts against deployed production assets, repository definitions, architecture rules, shared-identity access and existing ADO work. Distinguish what is required, what is deployed, what is defined in code and what is planned.

**Story example:** The churn model requires a customer source. The repository contains a shortcut definition, but the production lakehouse and backlog reveal whether it is deployed or still being introduced.

**Practical check:** Compare a sample discovery artifact with a repository snapshot, deployed inventory and backlog. Classify requirements as reuse, link to planned work, extend, refactor or create; record evidence and unresolved decisions.

**Takeaway:** The implementation backlog emerges from discovery and rationalization.

### 12.08 · Before you build, look and link

**Teaching point:** Existing or already planned platform work should be found before a new task is created.

**Definition:** For a required Bronze source, identify its canonical ADLS path and intended contract. Check the deployed lakehouse first; if a suitable shortcut exists, verify and reuse it. Otherwise search ADO for the same planned asset and link the migration to the existing work instead of duplicating it.

**Story example:** Two migration features require the same customer shortcut. The first has already created a task; the second links to it rather than opening another.

**Practical check:** Use a sandbox inventory and backlog containing a matching deployed shortcut, a planned shortcut and a genuinely missing shortcut. For each, document the correct reuse, dependency link or next access check.

**Takeaway:** Create an asset once and make its consumers visible.

### 12.09 · Plan the permission dependency

**Teaching point:** A missing source may require access work before implementation can begin.

**Definition:** If neither a suitable deployed shortcut nor planned work exists, verify access through the intended approved shared workload identity. If access is confirmed, propose the shortcut task. If access is missing, search for an existing access request or propose a request task, then make shortcut creation depend on access being granted and verified. Unknown access must be resolved, not assumed.

**Story example:** The engineer can read customer data with a personal account, but the shared identity cannot. Request access for that identity before building its shortcut.

**Practical check:** Given three training cases with verified access, missing access and unknown access, propose only the necessary work items and links. Show that a shortcut cannot be marked ready just because personal access works.

**Takeaway:** Expose access blockers early and sequence the work that resolves them.

### 12.10 · Build a dependency-aware work graph

**Teaching point:** A backlog can express which work must finish first and which can proceed independently.

**Definition:** Use standardized ADO items and directional prerequisite links to form an intended directed acyclic graph of execution work. Keep hierarchy and Related links separate from sequencing edges. Shared work has one canonical item with multiple dependent consumers; detect cycles, missing prerequisites and blocked items.

**Story example:** One access task unlocks a Bronze shortcut, which unlocks a shared Silver transformation and two model-specific Gold products. An unrelated pipeline can proceed in parallel.

**Practical check:** Draw the graph for two model features and a shared shortcut. Label prerequisite directions, identify eligible tasks, introduce a cycle and find it before approving the plan.

**Takeaway:** Sequence the work by real dependencies, not simply by feature or backlog order.

### 12.11 · Approve the engineering delta

**Teaching point:** Planning produces an evidence-backed proposal before new implementation work is authorized.

**Definition:** Use the agreed epic, feature, story and task templates to propose outcomes, canonical assets, ownership, acceptance checks, risk and dependencies. Review the smallest complete change with the responsible lead, then create or link approved work. Preserve reuse and no-change decisions; reconcile again if platform or backlog state changes.

**Story example:** Every migration feature starts with Validate Legacy Dependencies and Rationalize & Plan Migration. The latter proposes only the implementation stories and tasks justified by the evidence.

**Practical check:** Review a mock plan, remove a duplicate task, resolve an access prerequisite and identify an unsupported assumption. Approve the corrected plan before publishing its implementation items in a training board.

**Takeaway:** Standardize how we plan, not what every migration must build.

**Bridge to [Chapter 15](15-the-execution-factory.md).** How can engineers and agents repeatedly deliver eligible work and demonstrate that it is done?
