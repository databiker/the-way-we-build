# What is OneLake?

**Guide ID:** 02.03

**Status:** Draft manuscript

Do Fabric workspaces each need their own storage account?

Fabric provides **OneLake**, a shared organizational data lake. Each Fabric tenant has one OneLake. Within that shared organization, workspaces and data items provide structure and distribute responsibility. OneLake is built on Azure Data Lake Storage Gen2, so the storage foundation we just met sits beneath Fabric's shared lake. We do not need to provision our own Azure storage account to use OneLake. OneLake is not a second workspace we need to create for this exercise. [OneLake — unified data storage](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview#unified-data-storage) · [Fabric overview — OneLake](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview)

Let's extend our practice address just far enough to recognize it:

| Level | Our example | What to identify |
| --- | --- | --- |
| Tenant | `PracticeCo` | The organizational environment containing OneLake. |
| Workspace | `CustomerPractice` | The container holding our related items. |
| Data item | `CustomerData` | The lakehouse we are visiting. |
| Areas within the lakehouse | **Files** and **Tables** | The two areas we will explore next. |

Open the training lakehouse by selecting its item in the workspace. In the **Lakehouse explorer**, locate **Files** and **Tables**. For now, simply identify them; there is no need to upload a file, run code or inspect a customer record. Both belong to the lakehouse's view of data in OneLake. [Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer) · [OneLake lakehouse quickstart](https://learn.microsoft.com/en-us/fabric/onelake/create-lakehouse-onelake)

If the lakehouse will not open, record where you stopped and ask the training organizer to confirm the sandbox and access. If you are following on paper, use the address table to identify the containing workspace and item; the expected pair is `CustomerPractice` and `CustomerData`. Neither route requires changing permissions.

Finish this sentence using your own confirmed observations, or explicitly label it as the fictional example: “I am using Fabric. The lakehouse ___ belongs to workspace ___. Its Files and Tables are organized within OneLake.” Separately record the assigned capacity and your role, marking unknowns rather than guessing.

Shared storage has a limit. Shared storage does not mean everyone may open every record. Seeing an item in a list also does not prove that we can read all its data. Workspace roles and data permissions still matter. [Workspace roles and data access](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces)

We have located a place to investigate. We have not yet established which customer records it exposes or where those records originated. Next we will open the lakehouse more carefully, recognize a table and follow the reference that may lead us to data held elsewhere.

[Topic overview](README.md) · [Supporting research](../01-fabric-ecosystem/research/02.01-enter-the-fabric-world.md)
