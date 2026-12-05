# Chapter 12 · The engineering factory

**Draft lesson outline.** The reader has learned how to equip an engineer or agent with a discoverable workshop. Now consider many engineers and agents working on one platform. Introduce the factory as a repeatable process with explicit inputs, outputs, handoffs, evidence and accountability. Use the migration campaign to distinguish the semantic model as a unit of discovery and release from the shared asset as a unit of implementation. The next chapters explore the individual processes in depth.

**Learner's question:** How do we coordinate repeatable engineering across a shared workshop?

## From a workshop to a factory

The workshop equips the engineer to perform the work. A factory coordinates a repeatable kind of work through that environment. In the migration example, there are four complementary processes:

- [Discovery](13-the-discovery-factory.md) produces structured evidence of what the deployed models require.
- [Planning](14-the-planning-factory.md) reconciles requirements and current state into approved, dependency-aware work.
- [Execution](15-the-execution-factory.md) delivers eligible work and produces implementation and validation evidence.
- [Optimization](16-the-optimization-factory.md) examines the evolving codebase and produces evidence-backed improvement opportunities for planning.

Discovery and optimization are independent producers of engineering demand. Planning coordinates both. Execution updates the platform and work records, which inform later planning and optimization. The implementation can use agents, deterministic tools or human procedures as appropriate; the repeatable process and its contracts matter more than the particular implementation.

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

**Bridge to [Chapter 13](13-the-discovery-factory.md).** What does each deployed model actually require, and how can we find out at scale?
