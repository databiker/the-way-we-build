# Chapter 11 · The engineering workshop

**Draft lesson outline.** Several assignments have produced shared engineering assets. Organize the environment so a fresh engineer or agent can find authoritative guidance, tools, examples, and the contracts that carry information between processes.

**Learner's question:** What will the next engineer need on day one?

### 11.01 · The engineering workshop

**Teaching point:** The shared environment equips humans and agents to work consistently.

**Definition:** A repository and connected engineering environment can provide architecture, standards, skills, tools, validation and reusable implementation patterns.

**Story example:** Our engineer no longer needs to ask where every blueprint or tool lives. The room is organized around the work.

**Practical check:** Introduce a fresh agent to a training repository. Give it a scoped work order and observe how it discovers governing guidance and examples.

**Takeaway:** Design the environment so competent engineers can discover what they need.

### 11.02 · Instructions and discoverability

**Teaching point:** Shared guidance should be authoritative, scoped and easy to find.

**Definition:** Always-loaded repository instructions provide essential orientation and constraints. Task-specific rules and skills should be discoverable rather than repeated in every prompt.

**Story example:** The entrance sign explains where to find the rules; the detailed manuals remain on the relevant shelves.

**Practical check:** Review repository instructions. Identify repeated material, ambiguous authority and missing links; propose the smallest helpful correction.

**Takeaway:** Keep essential instructions concise and make deeper guidance discoverable.

### 11.03 · Durable knowledge and templates

**Teaching point:** Project knowledge should outlive individual agent conversations.

**Definition:** Versioned architecture decisions, documentation, validated examples and reusable templates give new engineers and agents a reliable place to start.

**Story example:** File approved blueprints in the archive and keep blank work order forms ready for the next assignment.

**Practical check:** Start a new session using only the recorded work order and repository. Verify whether it can reconstruct the current state and dependencies.

**Takeaway:** Engineering progress should survive a fresh desk.

### 11.04 · A contract between two processes

**Teaching point:** A repeatable process needs outputs the next process can reliably understand.

**Definition:** A structured artifact is a durable record with a versioned schema, stable identifiers, required fields and explicit unknowns. JSON is one possible representation; a schema can validate its shape, but evidence is still needed to validate its claims.

**Story example:** Two engineers file their source findings using the same form, so a third engineer can compare them without reading two conversations.

**Practical check:** Create two small JSON records for the same kind of source finding. Validate their required fields and version, then show that an unresolved source remains distinguishable from a verified one.

**Takeaway:** Standardize the handoff rather than forcing every agent to reason in the same way.

### 11.05 · What is harness engineering?

**Teaching point:** Harness engineering shapes how a model can reason, act and operate reliably.

**Definition:** The harness encompasses runtime, tools, context assembly, constraints, execution loops and feedback. Repository guidance and skills can help shape behavior within it.

**Story example:** A capable engineer receives the right tools, an organized desk, rules for safe work and feedback from the environment.

**Practical check:** Run the same task with one targeted change to instructions, tools or validation. Compare outcomes rather than assuming more structure is better.

**Takeaway:** Aim for minimum effective augmentation.

**Bridge to [Chapter 12](12-the-engineering-factory.md).** How do we coordinate repeatable engineering and keep improving the platform?
