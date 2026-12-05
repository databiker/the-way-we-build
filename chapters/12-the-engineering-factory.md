# Chapter 12 · The engineering factory

**Draft lesson outline.** The reader understands agents, work orders, shared platform assets, validation and the workshop. Use a migration campaign to show how discovery and optimization produce engineering demand, planning creates a connected work graph, and execution changes the platform with verifiable evidence. Finish by distinguishing the established approach from a possible future generation system.

**Learner's question:** How do we coordinate repeatable engineering and keep improving the platform?

## 1. From individual work to coordinated delivery

### 12.01 · Validation and evidence

**Teaching point:** A result needs observable evidence, not just a confident completion statement.

**Definition:** Choose checks proportionate to risk: inspect diffs, test data, run code and verify runtime behavior, permissions or parity where relevant.

**Story example:** Inspect the refrigerator's actual temperature and electrical safety rather than accept a polished blueprint as proof it works.

**Practical check:** For a sample work order, list required checks and distinguish local validation from deployed Fabric runtime evidence.

**Takeaway:** Done means the acceptance criteria have been demonstrated.

### 12.02 · The engineering factory

**Teaching point:** The factory coordinates the flow of work through the workshop.

**Definition:** Work selection, assignment, dependencies, execution, review, approval and delivery require shared state and clear human accountability.

**Story example:** Several engineers share facilities and tools. A dispatcher prioritizes assignments and routes completed work to the right reviewers.

**Practical check:** Trace a real or synthetic work item from backlog through implementation and review. Identify handoffs, decision owners and bottlenecks.

**Takeaway:** The work order carries the work; the workshop enables it; the factory moves it.

### 12.03 · One platform, many migrations

**Teaching point:** A semantic model is a unit of discovery and release, but shared platform components are units of engineering work.

**Definition:** A model-by-model migration should contribute to a common architecture. Treat reusable Bronze, Silver and Gold assets as shared capabilities with explicit contracts and downstream consumers.

**Story example:** A churn model and a customer growth model need the same customer source. The second should not create a second shortcut merely because it is a different feature.

**Practical check:** Draw two model features over a shared source and transformation. Identify which work belongs to the platform and which is specific to each model.

**Takeaway:** Migrate models individually without building isolated implementations.

## 2. The discovery factory

### 12.04 · The discovery factory

**Teaching point:** Use a repeatable investigation to understand a deployed model before deciding what to build.

**Definition:** The process may combine agents, scripts, metadata queries and deterministic extraction: inspect the model, trace upstream lineage to terminal sources, capture semantic and security contracts, record consumers and preserve evidence. Target-platform rationalization and ADO planning belong to the next process.

**Story example:** Give the engineer a model identifier and workspace. They trace its actual bindings and transformations instead of assuming which customer tables it needs.

**Practical check:** Run a read-only discovery procedure on one training model. Verify a sample of its lineage against deployed definitions and explicitly record an inaccessible upstream source.

**Takeaway:** Discovery establishes requirements; it does not create the implementation plan.

### 12.05 · The discovery output contract

**Teaching point:** Every model discovery should produce findings that can be compared across runs.

**Definition:** A proposed versioned JSON schema includes model and workspace identity, capture time, semantic contract, lineage nodes and edges, canonical terminal sources, transformation rules, consumers, security, evidence references and unresolved findings. Human-readable summaries are derived from the structured evidence.

**Story example:** Two models refer to the same storage path using different table aliases; their discovery artifacts preserve the aliases and expose the same canonical source identity.

**Practical check:** Validate two sample artifacts against a common schema. Join their terminal-source records by canonical identity; inspect the referenced evidence and ensure missing information is not represented as an empty requirement.

**Takeaway:** Make discovery evidence usable by the next engineer or process.

### 12.06 · Discover broadly, deliver incrementally

**Teaching point:** Discovery can run across the estate without requiring simultaneous implementation.

**Definition:** Independent model investigations can run in bounded parallel batches using the same procedure and schema. Capture per-run status and evidence, retry failures selectively, and aggregate only validated findings; do not gate all delivery on every discovery finishing.

**Story example:** A handful of engineers run discovery across a portfolio of 25 illustrative models. Shared sources appear in the aggregated findings while ready migrations continue.

**Practical check:** Run the same procedure on three sample models in parallel or in a simulated batch. Compare schema validity and shared requirements, and retain a failed discovery as an explicit exception.

**Takeaway:** Scale discovery independently of implementation capacity.

## 3. The planning factory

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

## 4. The execution factory

### 12.12 · The execution factory

**Teaching point:** An engineer or agent can execute an approved work order through the shared workshop.

**Definition:** Select eligible work using current dependency status, claim ownership, discover repository guidance and skills, use the appropriate branch, implement the bounded change and collect acceptance evidence. Recheck prerequisites and escalate ambiguous or blocked work rather than bypassing them.

**Story example:** After access is verified, the shortcut task becomes eligible. Two independent tasks can run in separate contexts while a dependent transformation waits.

**Practical check:** Have two fresh agent sessions inspect a synthetic ADO graph. Assign distinct ready tasks, confirm that neither attempts a blocked task, and inspect their changes and evidence.

**Takeaway:** The factory repeatedly moves ready work through the workshop.

### 12.13 · Pull requests and quality gates

**Teaching point:** Changes enter the shared baseline through a review and integration process.

**Definition:** A pull request proposes merging a branch. Reviews, branch policies and automated checks provide safeguards before integration; required evidence varies by risk.

**Story example:** An engineer submits an updated blueprint for inspection before it becomes the official design.

**Practical check:** Open a sandbox PR, review the diff, confirm linked work and acceptance evidence, and observe policy results before merging.

**Takeaway:** Review the change and its evidence, not just the agent's summary.

### 12.14 · Automation and orchestration

**Teaching point:** Coordinate repeated activities without confusing automation with accountability.

**Definition:** Automations can detect events, run checks, route work or report exceptions. Humans define ownership, boundaries and approval gates for consequential changes.

**Story example:** The dispatcher uses reliable signals and standard routes instead of asking every worker to check every task manually.

**Practical check:** Identify one repetitive, low-risk handoff or check. Design its trigger, input, output, failure path and responsible owner.

**Takeaway:** Automate repetitive coordination while keeping responsibility explicit.

### 12.15 · Close the loop with production evidence

**Teaching point:** Completed code and deployed behavior are different kinds of evidence.

**Definition:** After implementation and review, verify the deployed asset, identity, data contract and model parity as applicable. Link the work item to code and validation evidence; update the asset inventory and backlog state. Subsequent planning reconciles this updated state.

**Story example:** A merged shortcut definition is not enough to unblock a transformation if the shortcut is not yet deployed and readable through the intended identity.

**Practical check:** Trace a training change from commit to deployment and runtime verification. Update its work record only to the state supported by evidence, then re-evaluate downstream readiness.

**Takeaway:** Every completed change becomes trustworthy context for the next one.

## 5. The optimization factory

### 12.16 · The optimization factory

**Teaching point:** Continuously improve the existing codebase and data architecture independently of new migration demand.

**Definition:** Inspect repository code, deployed assets, lineage, telemetry, architecture rules and check results for duplicate logic, unnecessary complexity, performance bottlenecks, unused assets and drift. The process identifies and evaluates improvement opportunities rather than optimizing the factory's own workflow.

**Story example:** Several migrated models introduced similar notebooks; an estate-wide scan suggests extracting one shared parameterized implementation.

**Practical check:** Inspect a small set of synthetic notebooks and usage evidence. Identify a potential consolidation and explain which consumers and contracts might be affected.

**Takeaway:** Incremental delivery need not mean permanent accumulation of technical debt.

### 12.17 · Rules, checks and agent judgment

**Teaching point:** Use deterministic checks for repeatable facts and agent reasoning for interpretation where useful.

**Definition:** Version the rules and scripts used for static analysis, configuration validation, duplication candidates and operational thresholds. Record which check fired, its inputs and result. Agents can investigate context and propose changes, but a flag is not proof that a refactor is safe.

**Story example:** A script finds two similar transformations; an agent compares their grain, business rules and consumers before suggesting shared logic.

**Practical check:** Run a simple duplicate-pattern or naming check against training code. Inspect a false positive and record why the flagged assets should remain distinct.

**Takeaway:** Make the facts reproducible and the judgment reviewable.

### 12.18 · Feed improvement opportunities into planning

**Teaching point:** Optimization proposals and discovery findings are two sources of engineering demand.

**Definition:** Use a versioned artifact recording finding type, affected asset identities, evidence, proposed change, expected benefit, effort, risk, affected consumers and validation requirements. Planning deduplicates and prioritizes proposals alongside migration needs; execution delivers approved changes and measures the actual outcome.

**Story example:** An optimization proposal recommends replacing repeated notebooks with a reusable utility while a new migration needs the same logic. The planning factory coordinates both.

**Practical check:** Draft one structured optimization proposal with a measurable before-and-after check. Reconcile it against planned work and identify the prerequisites and regression tests before approval.

**Takeaway:** Discovery finds what is missing; optimization finds what could be better; planning coordinates both.

## 6. Improving the workshop and looking ahead

### 12.19 · Work order 08: Improve the system

**Teaching point:** Use the evidence from the engineering campaign to improve the workshop.

**Definition:** Review failures, unnecessary steps, blocked access, missing guidance and validation gaps. Propose a small change with a measurable hypothesis.

**Story example:** After several assignments, examine whether better signs, tools or procedures would let the next engineer complete the work more effectively.

**Practical check:** Repeat a representative task with and without the proposed improvement; assess quality, cycle time, credit use and human intervention. Seek approval before adopting it.

**Takeaway:** The factory should produce better work and evidence for improving the workshop.

### 12.20 · From migration to generation

**Teaching point:** The same engineering system could eventually explore new analytical capabilities rather than only migrate existing ones.

**Definition:** A possible future direction is to generate candidate analytical models from governed source data, business context and reusable data products in isolated environments. Evaluate correctness, security, usefulness, overlap, cost and dependencies before approved promotion, consolidation or retirement. This is a proposed evolution, not an existing production capability.

**Story example:** After the old churn model is migrated, the team explores a candidate retention analysis over shared customer data. Some experiments become governed products and others are discarded.

**Practical check:** Sketch a candidate generation and evaluation loop for a training dataset. Define a promotion gate, an overlap check and a retirement safeguard for downstream consumers.

**Takeaway:** The migration is finite; the repeatable engineering capability can outlive it.

**Closing question.** Now that we have a way to discover, plan, execute and improve work, what other analytical capabilities could the same workshop and factories support? Treat future autonomous generation as a hypothesis to evaluate, not as a promised capability.
