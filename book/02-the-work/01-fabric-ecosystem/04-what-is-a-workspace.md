# What is a workspace?

**Guide ID:** 02.02

**Status:** Draft manuscript

A lakehouse called `CustomerData` can exist in more than one workspace.

A Fabric **workspace** organizes related items and supports collaboration. Its item list tells us what is there; workspace roles help determine what people can do. The standard roles are Admin, Member, Contributor and Viewer. We will examine access properly in the identity and permissions topic. Here we only identify the assigned role. [Workspaces](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces) · [Workspace roles](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces)

A **capacity** is a pool of computing resources used to run Fabric work. It is distinct from the workspace that organizes the items. Several workspaces can use the same capacity. More computing power does not, by itself, give someone permission to use the data. [Licenses and capacity — core building blocks](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#core-building-blocks)

Here is the rest of our fictional training record:

| Detail | Practice value |
| --- | --- |
| Organization's Fabric tenant | `PracticeCo` |
| Workspace | `CustomerPractice` |
| Lakehouse item | `CustomerData` |
| Learner's assigned workspace role | Contributor |
| Capacity assigned to the workspace | `LearningCapacity` |

A **tenant** is the organization's environment in which Fabric runs. For this example, `PracticeCo` is that outer organizational boundary. The capacity belongs to the tenant too; it is a resource assignment, not another folder between the workspace and its items. [Licenses and capacity — tenant and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#tenant)

Point to the value that answers each question: Where are the items organized? What role was assigned to the learner? Which resource pool runs the work? You should find `CustomerPractice`, Contributor and `LearningCapacity`. Swapping the last two would confuse permission with computing resources.

In a live sandbox, record the workspace name from its header and two item names and types from its list. Confirm your assigned role and the assigned capacity with the workspace administrator, or inspect the relevant access and workspace settings if your permissions allow. Administrators manage workspace configuration; those controls may be unavailable to you. Record “unconfirmed” for anything you cannot verify. Keep all settings unchanged. [Workspace layout and settings](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces#workspace-settings)

We can now give our teammate a better answer: “The `CustomerData` lakehouse in the `CustomerPractice` workspace.” That tells them where we looked. It still leaves a question about the storage behind that address.

[Topic overview](README.md) · [Supporting research](research/02.01-enter-the-fabric-world.md)
