# Chapter 4 · Git and Azure DevOps

**Draft lesson outline.** The reader has made and verified a small change. Now another engineer needs to discover that work, understand its history and coordinate the next assignment without relying on a private conversation.

**Learner's question:** How can a teammate see what I changed?

### 04.01 · Meet Git

**Teaching point:** Git records the evolution of tracked project files.

**Definition:** A repository contains files and history. A commit records a snapshot of staged changes; a diff shows changes between versions or working files.

**Story example:** We retain the earlier refrigerator blueprint as we improve the cooling design, rather than overwrite every prior version.

**Practical check:** In a sandbox repository, inspect git status, make a small change, inspect git diff and create a commit with a meaningful message.

**Takeaway:** The desk is temporary. The recorded work is durable.

### 04.02 · Branches and working copies

**Teaching point:** A branch lets work evolve separately from the shared baseline.

**Definition:** Clone a repository to a working copy, branch from the correct baseline, commit changes and push them to the remote. Pull and merge integrate work.

**Story example:** Two engineers explore different cooling designs without immediately changing the approved blueprint.

**Practical check:** Create a training branch, make a commit and inspect the difference from main. Explain why a branch does not prevent all conflicts.

**Takeaway:** Give the agent a bounded place to make changes.

### 04.03 · Meet Azure DevOps

**Teaching point:** Azure DevOps connects work tracking, code review and delivery.

**Definition:** Azure Boards tracks work items and status; Azure Repos hosts source control and reviews; Azure Pipelines automates build, test and delivery tasks.

**Story example:** A shared assignment board tracks the refrigerator project while the archive records how its design changes.

**Practical check:** Find a training work item and its repository. Identify the expected status, owner, acceptance criteria and related changes.

**Takeaway:** Git records changes. Azure DevOps helps coordinate and deliver work.

### 04.04 · From epic to task

**Teaching point:** A shared vocabulary makes the size and purpose of an assignment clear.

**Definition:** For this team's proposed hierarchy, an epic describes a larger outcome, a feature a cohesive deliverable, a user story a verifiable outcome and a task a bounded executable work order. The hierarchy expresses decomposition, not execution order.

**Story example:** A churn migration is a feature; validating its legacy dependencies is a story; requesting access to a particular source is a task when needed.

**Practical check:** Given a sample migration, sort four example work items into their intended levels and explain why each belongs there. Do not generate implementation tasks before the requirements are understood.

**Takeaway:** Agree on what each work item means before filling the board.

### 04.05 · Make the work findable

**Teaching point:** The next engineer or agent should be able to discover planned work without knowing who wrote it.

**Definition:** Use consistent templates, searchable titles, canonical source or asset identifiers, explicit scope, ownership and acceptance criteria. Names alone do not establish that two assets are equivalent.

**Story example:** Two engineers call the same customer source by different names, but both work orders record the same ADLS location.

**Practical check:** Compare a vague shortcut task with a templated one. Search a training backlog using the source identifier, then verify the intended target and scope.

**Takeaway:** Write a work item for the next person who needs to find it.

### 04.06 · Connect the work

**Teaching point:** Hierarchy, related work and execution dependencies express different relationships.

**Definition:** Use parent and child to organize scope, Related to connect relevant context, and directional predecessor and successor links when one outcome must precede another. A shared task has one owning parent but may be linked to several consumers.

**Story example:** One permission request must finish before a shortcut is created; two migration stories need that same shortcut.

**Practical check:** Sketch the work items and label ownership separately from prerequisite arrows. Add links in a sandbox backlog and check that the direction agrees with what must finish first.

**Takeaway:** A shared assignment board becomes useful when it tells us how the work connects.

**Bridge to [Chapter 5](05-tools-mcp-and-skills.md).** How could another engineer repeat the shortcut assignment?
