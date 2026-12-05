# Chapter 5 · Tools, MCP and skills

**Draft lesson outline.** The reader understands the assignment, identity and shared work record. Repeat the same shortcut work order with a better-equipped agent, separating reusable procedural guidance from the tools that carry out actions.

**Learner's question:** How could another engineer repeat the shortcut assignment?

### 05.01 · What is an MCP server?

**Teaching point:** MCP connects a compatible AI client to capabilities exposed by a server.

**Definition:** A Model Context Protocol server can expose tools, resources or prompts. The client and its configuration determine availability and permissions.

**Story example:** Instead of sending our engineer to every facility manually, we provide controlled service counters for requesting information or actions.

**Practical check:** Inspect an approved ADO or Fabric MCP connection. Ask for a read-only discovery operation and inspect the returned result.

**Takeaway:** MCP makes capabilities accessible; it does not make them automatically authorized or correct.

### 05.02 · What is a skill?

**Teaching point:** A skill packages reusable guidance for a recurring kind of work.

**Definition:** A skill can provide task-specific instructions, references and supporting resources that are discoverable when relevant. It differs from an action interface.

**Story example:** A reusable shortcut-creation guide tells the engineer how to perform the procedure; the MCP server supplies a way to interact with the system.

**Practical check:** Find an approved shortcut skill, compare it with the work order and inspect its validation guidance before execution.

**Takeaway:** Skills explain how; tools provide ways to act.

### 05.03 · Work order 01: Repeat the mission

**Teaching point:** Repeat the shortcut assignment in a fresh context with improved guidance.

**Definition:** Compare the original workflow with a version that uses approved skills and tools. Keep the requirements and test environment stable.

**Story example:** The same engineer returns to the same assignment with a better-organized desk and a procedure book.

**Practical check:** Measure success, time, credit use, questions, changes and validation evidence. Record which additions helped and which added overhead.

**Takeaway:** Test whether augmentation improves outcomes.

**Bridge to [Chapter 6](06-data-engineering-building-blocks.md).** How do I bring in the next table?
