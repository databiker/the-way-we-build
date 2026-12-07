# The engineering factory

**Guide ID:** 12.02

**Status:** Draft outline

Introduce repeatable engineering processes, handoffs and the evidence needed to trust work.

An engineering environment provides the resources and safeguards for delivery. An engineering factory coordinates repeatable work through that environment. In the migration example, there are four complementary processes:

- [Discovery](../../02-discovery-factory/README.md) produces structured evidence of what the deployed models require.
- [Planning](../../03-planning-factory/README.md) reconciles requirements and current state into approved, dependency-aware work.
- [Execution](../../04-execution-factory/README.md) delivers eligible work and produces implementation and validation evidence.
- [Optimization](../../05-optimization-factory/README.md) examines the evolving codebase and produces evidence-backed improvement opportunities for planning.

Discovery and optimization are independent producers of engineering demand. Planning coordinates both. Execution updates the platform and work records, which inform later planning and optimization. The implementation can use agents, deterministic tools or human procedures as appropriate; the repeatable process and its contracts matter more than the particular implementation.

Work selection, assignment, dependencies, execution, review, approval and delivery require shared state and clear human accountability.

Trace a real or synthetic work item from backlog through implementation and review. Identify handoffs, decision owners and bottlenecks.

The work order carries the work; the workshop enables it; the factory moves it.

[Topic overview](../README.md) · [Supporting research](research.md)
