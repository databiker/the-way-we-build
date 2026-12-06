# The planning factory

Reconcile evidence with existing and planned assets, resolve permissions, and approve dependency-aware work.

## Guides

- [12.07 · The planning factory](12.07-the-planning-factory.md)
- [12.29 · How do we reconcile required and existing assets?](12.29-how-do-we-reconcile-required-and-existing-assets.md)
- [12.30 · What is the engineering delta?](12.30-what-is-the-engineering-delta.md)
- [12.08 · Before you build, look and link](12.08-before-you-build-look-and-link.md)
- [12.09 · Plan the permission dependency](12.09-plan-the-permission-dependency.md)
- [12.10 · Build a dependency-aware work graph](12.10-build-a-dependency-aware-work-graph.md)
- [12.31 · How do we detect invalid dependencies?](12.31-how-do-we-detect-invalid-dependencies.md)
- [12.32 · How do we prioritize and size the work?](12.32-how-do-we-prioritize-and-size-the-work.md)
- [12.33 · How do we publish a plan without duplicating work?](12.33-how-do-we-publish-a-plan-without-duplicating-work.md)
- [12.11 · Approve the engineering delta](12.11-approve-the-engineering-delta.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **12.07:** Compare discovery evidence with the repository, deployed environment and planned work. Compare a discovered dependency with deployed assets, repository definitions and existing planned work. Establish current state before deciding what to reuse or create.
- **12.08, 12.09:** Look before building, link existing work and expose shared-identity prerequisites. Demonstrate deployed reuse, linking existing work and justified creation across known, denied and unknown shared-identity access cases. Resolve or expose access and reuse dependencies before constructing the work graph.
- **12.10, 12.11:** Establish directional dependencies and approve only justified engineering changes. Build and validate the graph for both models; remove duplicate work, detect a cycle, obtain review and create or link the approved training work. Recheck deployed and planned state before publishing so a stale proposal cannot create duplicate work. Leave implementation to the execution factory.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
