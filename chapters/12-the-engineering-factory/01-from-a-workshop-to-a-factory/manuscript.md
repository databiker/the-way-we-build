# From a workshop to a factory

**Status:** Draft outline

Introduce repeatable engineering processes, handoffs and the evidence needed to trust work.

The workshop equips the engineer to perform the work. A factory coordinates a repeatable kind of work through that environment. In the migration example, there are four complementary processes:

- [Discovery](../../13-the-discovery-factory/README.md) produces structured evidence of what the deployed models require.
- [Planning](../../14-the-planning-factory/README.md) reconciles requirements and current state into approved, dependency-aware work.
- [Execution](../../15-the-execution-factory/README.md) delivers eligible work and produces implementation and validation evidence.
- [Optimization](../../16-the-optimization-factory/README.md) examines the evolving codebase and produces evidence-backed improvement opportunities for planning.

Discovery and optimization are independent producers of engineering demand. Planning coordinates both. Execution updates the platform and work records, which inform later planning and optimization. The implementation can use agents, deterministic tools or human procedures as appropriate; the repeatable process and its contracts matter more than the particular implementation.

### 12.01 · Validation and evidence

Inspect the refrigerator's actual temperature and electrical safety rather than accept a polished blueprint as proof it works. A result needs observable evidence, not just a confident completion statement. Choose checks proportionate to risk: inspect diffs, test data, run code and verify runtime behavior, permissions or parity where relevant.

For a sample work order, list required checks and distinguish local validation from deployed Fabric runtime evidence.

Done means the acceptance criteria have been demonstrated.

### 12.02 · The engineering factory

Several engineers share facilities and tools. A dispatcher prioritizes assignments and routes completed work to the right reviewers. The factory coordinates the flow of work through the workshop. Work selection, assignment, dependencies, execution, review, approval and delivery require shared state and clear human accountability.

Trace a real or synthetic work item from backlog through implementation and review. Identify handoffs, decision owners and bottlenecks.

The work order carries the work; the workshop enables it; the factory moves it.

[Chapter overview](../README.md) · [Next section](../02-one-platform-many-migrations/manuscript.md)
