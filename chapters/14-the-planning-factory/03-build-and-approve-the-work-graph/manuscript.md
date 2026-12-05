# Build and approve the work graph

**Status:** Draft manuscript

The cards are justified. Now draw only the arrows that say one result must exist before another can proceed.

### 12.10 · Build a dependency-aware work graph

Open the campaign's plan.json. WO-PRODUCT-VERIFY precedes CHURN-CONNECT and GROWTH-CONNECT; each connection precedes its own release. This **directed acyclic graph** has arrows with a direction and no dependency cycle. Hierarchy still names scope ownership, not order.

campaign.py's order function rejects missing prerequisite IDs and detects a cycle. Its check injects CHURN-RELEASE as a predecessor of WO-PRODUCT-VERIFY; no item in that loop can start. Run the local rehearsal and inspect the exact cycle mutation before accepting its rejection. Remove it and identify the first ready item and the two connection tasks that can follow. This checks graph logic, not deployed readiness.

For live board links use Chapter 4's predecessor/successor convention. Verify both directions from the item views and ensure one shared task serves both consumers. [Microsoft: directional work links](https://learn.microsoft.com/en-us/azure/devops/boards/queries/link-type-reference?view=azure-devops)

### 12.11 · Approve the engineering delta

Each migration feature first validates legacy requirements, then rationalizes the plan. The responsible lead reviews required outcomes, reuse decisions, identities, acceptance, owners, prerequisites and risk. Keep the failed discovery attempt unresolved until evidence permits a new disposition.

Before publication, search deployed state and backlog again: someone may have completed or created the shared work while the proposal was reviewed. Remove a deliberate duplicate shortcut card and link the canonical item. Record the reviewer, candidate version and exact approved delta.

Only then create or link approved items in the sandbox. Preserve a mapping from the teaching labels to real work IDs. A manual human review/publication is sufficient; this book does not supply an automatic production-board writer. Stop for ambiguous ownership, a cycle, stale evidence or unknown access; allow two correction cycles or 45 minutes.

The output is approved eligible work and explicit blockers. It is not a promise that every item can start at once. Execution rechecks those signals before touching the workshop.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

