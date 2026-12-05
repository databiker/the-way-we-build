# Chapter 3 · The first work order and identity

**Draft lesson outline.** The reader can identify a shortcut and its target. The first formal work order makes the customer source available in the training lakehouse through an approved identity, with evidence that the intended access works.

**Learner's question:** Who can create that shortcut, and how do I prove it works?

### 03.01 · Meet the work order

**Teaching point:** A work order captures the intent, boundaries and definition of done.

**Definition:** A good assignment describes the desired outcome, scope, dependencies, constraints and observable acceptance criteria without prescribing unnecessary steps.

**Story example:** Our engineer receives an assignment to make an upstream customer table available in a training lakehouse.

**Practical check:** Write a work order with the exact source, destination, naming rule, approved identity and a query-based acceptance check.

**Takeaway:** Specify what must be true, not every action the agent must take.

### 03.02 · Who has the keys?

**Teaching point:** Identity, authentication and authorization answer different questions.

**Definition:** An identity represents a user or workload. Authentication establishes who is calling; authorization governs which actions and resources that identity may access.

**Story example:** The badge tells us who the engineer is; the lock decides whether that badge can open the storeroom.

**Practical check:** Draw the identity and permission boundaries for creating a shortcut and reading its target. Separate the two operations.

**Takeaway:** Having a key is not the same as having access to every door.

### 03.03 · User accounts and service principals

**Teaching point:** A human account and an application identity have different lifecycles.

**Definition:** A UPN is a user's sign-in name, not an identity type. A service principal represents an application or workload in a tenant; its authentication method can vary.

**Story example:** A named employee has a personal badge; an automated service can have its own badge, independent of the employee.

**Practical check:** Determine which identity is used by your interactive session and which identity a scheduled workload would use. Do not expose credentials.

**Takeaway:** Do not make unattended production workloads depend on a person unnecessarily.

### 03.04 · Managed and workspace identities

**Teaching point:** Managed credentials reduce the burden of maintaining secrets.

**Definition:** Azure managed identities are service principals with Azure-managed credentials. Fabric workspace identity is an automatically managed service principal associated with a workspace.

**Story example:** A facility has its own identity badge, issued and renewed by the platform rather than carried by an individual.

**Practical check:** Check whether the source and item support workspace identity. If not, identify the approved alternative and document permissions.

**Takeaway:** Prefer managed identity options where supported and approved.

### 03.05 · Work order 01: Create a shortcut

**Teaching point:** Make upstream customer data accessible in a training lakehouse.

**Definition:** Identify source and destination, confirm the supported authentication path, choose an approved identity, and make only the intended change.

**Story example:** The engineer opens the correct doorway instead of copying the stockroom or using a personal key by default.

**Practical check:** Acceptance: target is correct, naming and permissions follow policy, a query succeeds as the intended identity, and evidence is recorded.

**Takeaway:** The work is done when the intended data access is verified.

**Bridge to [Chapter 4](04-git-and-azure-devops.md).** How can a teammate see what I changed?
