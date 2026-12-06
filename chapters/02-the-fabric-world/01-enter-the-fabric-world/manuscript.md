# Enter the Fabric world

**Status:** Draft manuscript

The local test gave us something we could inspect. A business question will need that same habit, across a larger environment.

### 02.01 · What is Microsoft Fabric?

“Which customers are leaving, and what should we do about it?”

The business leader's question fits in a sentence. Answering it will take more than a sentence from our engineer. We need customer records, a way to work with them and a result someone can use. Before we ask an agent to help, we need to find where that work happens.

Picture a town with places for receiving supplies, processing them and serving customers. The activities are connected, but each place has a different job. Microsoft Fabric brings related data activities into a shared platform: bringing data in, preparing it, analyzing it and presenting results. It is a service we use online. First we will locate our work, then discover the storage it relies on. [Microsoft Fabric overview](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview)

The town helps us picture connected activities. In the actual software, we work with **items**: named things such as a lakehouse, a notebook, a pipeline or a report. We will learn their details when we need them. For now, notice the different jobs in this fictional practice workspace:

| Item name | Type | Job in our example |
| --- | --- | --- |
| `CustomerLanding` | Pipeline | Bring customer records into the practice environment. |
| `CustomerData` | Lakehouse | Hold the practice data we will inspect. |
| `PrepareCustomers` | Notebook | Run code to prepare customer records. |
| `CustomerOverview` | Report | Present results to the business reader. |

These are invented names and intended jobs, not records from a running system. Nothing in the list establishes that the items work or that the report answers the leader's question.

Try matching the leader's needs to the list. Which item would you investigate for bringing records in? Which for preparing them? Which for presenting a result? The intended matches are `CustomerLanding`, `PrepareCustomers` and `CustomerOverview`. We still need somewhere to inspect the data itself: `CustomerData`.

If you have a training environment, sign in at the [Fabric portal](https://app.fabric.microsoft.com/) with the account your training organizer supplied. Ask for an existing sandbox workspace and lakehouse you are allowed to inspect; this exercise does not require creating either. Open **Workspaces**, select that sandbox and look at its item list. Record one actual item name and its type for each of the three jobs, if present. A small sandbox may not contain all three; record “not present” rather than creating an item to fill the gap.

Without access, use the fictional list throughout this section. It lets you practice reading the map; it does not establish that you can navigate a live workspace. The live route below is a proposed exercise, not a walkthrough tested in a Fabric tenant for this draft.

Our first useful observation is a modest one: several kinds of work belong to the same platform. Now we need an address for the items we found.

### 02.02 · What is a workspace?

Our engineer says, “I found `CustomerData`.” A teammate asks, “In which workspace?”

A name alone is an incomplete address. In our practice town, a building gathers related activities. In Fabric, a **workspace** gathers related items so people can collaborate on them. Its item list tells us what is there; workspace roles help determine what people can do. The standard roles are Admin, Member, Contributor and Viewer. We will examine access properly in Chapter 3. Here we only identify the assigned role. [Workspaces](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces) · [Workspace roles](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces)

There is another part of the building picture: the power supply. A **capacity** is a pool of computing resources used to run Fabric work. It is distinct from the workspace that organizes the items. Several workspaces can use the same capacity. More computing power does not, by itself, give someone permission to use the data. [Licenses and capacity — core building blocks](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#core-building-blocks)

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

### 02.07 · What is blob storage?

**Cloud object storage for storing and retrieving large amounts of data.**

![Blob storage guide: a woodland storehouse represents the storage account; the sales and media containers visibly hold their named file blobs.](02.07-blob-storage.png)

Picture a storehouse. In Azure Blob Storage, the storage account provides the namespace, containers organize blobs, and a blob is a named object, such as `customers.csv`, `events.json` or `photo.jpg`.

- **Flexible:** Stores many kinds of files.
- **Scalable:** Handles large volumes of data.
- **Addressable:** Each blob has a name within a container.

Azure Data Lake Storage builds on Blob Storage, adding capabilities designed for analytics.

**Key takeaway:** Blob storage holds the data. Other tools give it structure and meaning.

[Azure Blob Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-overview) · [Storage account, container and blob](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-object-model) · [Azure Data Lake Storage](https://learn.microsoft.com/en-us/azure/storage/data-lake-storage/)

### 02.08 · What is a data lake?

**A centralized, scalable repository for diverse data, ready for processing and analysis.**

![Original data lake visual oracle: different kinds of data flow into a mountain lake, with key traits, a warehouse comparison and a takeaway.](../../../design/references/data-lake-slide.webp)

A data lake brings different kinds of data together without requiring everything to conform to a fixed structure first. It can retain original files and prepared data. Object storage is a common foundation.

- **Flexible:** Stores structured, semi-structured and unstructured data.
- **Scalable:** Accommodates large volumes of data.
- **Preserves source data:** Can retain data in its original format.

A data warehouse is designed for analytical use of organized data. The two concepts have different roles; they are not mutually exclusive.

**Key takeaway:** A data lake brings diverse data together for later refinement and use.

[Azure Data Lake Storage overview](https://learn.microsoft.com/en-us/azure/storage/data-lake-storage/)

### 02.09 · What is a data warehouse?

**Structured data organized for analytical questions.**

![Customer records are prepared into a warehouse table. A SQL query counts the two May customers marked Left, Ava and Mia, and returns two customers.](02.09-data-warehouse.png)

Imagine a collection of organized, related ledgers. Instead of searching through individual customer records, we can ask questions of the tables using SQL, a language for querying data.

- **Structured:** Organizes data into related tables.
- **Analytical:** Supports filtering, grouping and comparing business data.
- **Prepared:** Brings together data suited to analytical use.

In our fictional ledger, each customer appears once for May. Ava and Mia are marked Left; Ben is Active. A query counting the May customers marked Left returns two. This illustrates the idea, not a validated business definition of churn.

A lake can hold diverse source and prepared data; a warehouse specializes in structured analytics. In Fabric, the Warehouse item uses SQL and stores its data in OneLake. A warehouse does not automatically make its data or business definitions correct.

**Key takeaway:** A warehouse organizes data so we can answer business questions.

[Data storage options in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/store-data) · [Warehouse and Lakehouse decision guide](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-lakehouse-warehouse)

### 02.10 · Why combine a lake and a warehouse?

Picture a lakeside storehouse where we can keep incoming materials and work with organized ledgers without needing a separate storage system for each activity.

A **lakehouse** combines the flexible storage of a data lake with capabilities for working reliably with analytical tables. Data can remain in files while table formats and query engines provide structure, managed changes and ways to analyze it. It supports both data preparation and analysis. [Lakehouse overview](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview)

The picture does not mean we must deploy a separate lake and warehouse and connect them together. Nor does a lakehouse prescribe how we refine our data. We will decide how to organize the layers in Chapter 7. For now, keep the distinction between the place data lives and the capabilities we use to work with it.

### 02.03 · What is OneLake?

Do we need a separate data lake for every building in our town?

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

[Chapter overview](../README.md) · [Next section](../02-find-the-customer-data/manuscript.md)
