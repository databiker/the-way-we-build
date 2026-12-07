# The planning factory

Reconcile evidence with existing and planned assets, resolve permissions, and approve dependency-aware work.

## Guides

1. [The planning factory](01-the-planning-factory.md)
2. [How do we reconcile required and existing assets?](02-how-do-we-reconcile-required-and-existing-assets.md)
3. [What is the engineering delta?](03-what-is-the-engineering-delta.md)
4. [Before you build, look and link](04-before-you-build-look-and-link.md)
5. [Plan the permission dependency](05-plan-the-permission-dependency.md)
6. [Build a dependency-aware work graph](06-build-a-dependency-aware-work-graph.md)
7. [How do we detect invalid dependencies?](07-how-do-we-detect-invalid-dependencies.md)
8. [How do we prioritize and size the work?](08-how-do-we-prioritize-and-size-the-work.md)
9. [How do we publish a plan without duplicating work?](09-how-do-we-publish-a-plan-without-duplicating-work.md)
10. [Approve the engineering delta](10-approve-the-engineering-delta.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **12.07:** Compare discovery evidence with the repository, deployed environment and planned work. Compare a discovered dependency with deployed assets, repository definitions and existing planned work. Establish current state before deciding what to reuse or create.
- **12.08, 12.09:** Look before building, link existing work and expose shared-identity prerequisites. Demonstrate deployed reuse, linking existing work and justified creation across known, denied and unknown shared-identity access cases. Resolve or expose access and reuse dependencies before constructing the work graph.
- **12.10, 12.11:** Establish directional dependencies and approve only justified engineering changes. Build and validate the graph for both models; remove duplicate work, detect a cycle, obtain review and create or link the approved training work. Recheck deployed and planned state before publishing so a stale proposal cannot create duplicate work. Leave implementation to the execution factory.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
