# Start with a work order

**Status:** Draft outline

Define the desired result and distinguish identity, authentication and authorization.

### 03.01 · Meet the work order

Our engineer receives an assignment to make an upstream customer table available in a training lakehouse. A work order captures the intent, boundaries and definition of done. A good assignment describes the desired outcome, scope, dependencies, constraints and observable acceptance criteria without prescribing unnecessary steps.

Write a work order with the exact source, destination, naming rule, approved identity and a query-based acceptance check.

Specify what must be true, not every action the agent must take.

### 03.02 · Who has the keys?

The badge tells us who the engineer is; the lock decides whether that badge can open the storeroom. Identity, authentication and authorization answer different questions. An identity represents a user or workload. Authentication establishes who is calling; authorization governs which actions and resources that identity may access.

Draw the identity and permission boundaries for creating a shortcut and reading its target. Separate the two operations.

Having a key is not the same as having access to every door.

[Chapter overview](../README.md) · [Next section](../02-choose-the-right-identity/manuscript.md)
