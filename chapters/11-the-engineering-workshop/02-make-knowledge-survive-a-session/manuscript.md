# Make knowledge survive a session

**Status:** Draft outline

Capture durable decisions and define contracts between processes.

### 11.03 · Durable knowledge and templates

File approved blueprints in the archive and keep blank work order forms ready for the next assignment. Project knowledge should outlive individual agent conversations. Versioned architecture decisions, documentation, validated examples and reusable templates give new engineers and agents a reliable place to start.

Start a new session using only the recorded work order and repository. Verify whether it can reconstruct the current state and dependencies.

Engineering progress should survive a fresh desk.

### 11.04 · A contract between two processes

Two engineers file their source findings using the same form, so a third engineer can compare them without reading two conversations. A repeatable process needs outputs the next process can reliably understand. A structured artifact is a durable record with a versioned schema, stable identifiers, required fields and explicit unknowns. JSON is one possible representation; a schema can validate its shape, but evidence is still needed to validate its claims.

Create two small JSON records for the same kind of source finding. Validate their required fields and version, then show that an unresolved source remains distinguishable from a verified one.

Standardize the handoff rather than forcing every agent to reason in the same way.

[Chapter overview](../README.md) · [Next section](../03-design-the-harness/manuscript.md)
