# What is Microsoft Fabric?

**Guide ID:** 02.01

**Status:** Draft manuscript

The local test gave us something we could inspect. A business question will need that same habit, across a larger environment.

“Which customers are leaving, and what should we do about it?”

Answering this question requires customer data, processing, analysis and a way to present the result.

**Microsoft Fabric** is an integrated cloud analytics platform for ingesting, preparing, analyzing and presenting data. First we will locate our work, then discover the storage it relies on. [Microsoft Fabric overview](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview)

In Fabric, we work with **items**: named things such as a lakehouse, a notebook, a pipeline or a report. We will learn their details when we need them. For now, notice the different jobs in this fictional practice workspace:

| Item name | Type | Job in our example |
| --- | --- | --- |
| `CustomerLanding` | Pipeline | Bring customer records into the practice environment. |
| `CustomerData` | Lakehouse | Hold the practice data we will inspect. |
| `PrepareCustomers` | Notebook | Run code to prepare customer records. |
| `CustomerOverview` | Report | Present results to the business reader. |

These are invented names and intended jobs, not records from a running system. Nothing in the list establishes that the items work or that the report answers the leader's question.

Try matching the leader's needs to the list. Which item would you investigate for bringing records in? Which for preparing them? Which for presenting a result? The intended matches are `CustomerLanding`, `PrepareCustomers` and `CustomerOverview`. We still need somewhere to inspect the data itself: `CustomerData`.

If you have a training environment, sign in at the [Fabric portal](https://app.fabric.microsoft.com/) with the account your training organizer supplied. Ask for an existing sandbox workspace and lakehouse you are allowed to inspect; this exercise does not require creating either. Open **Workspaces**, select that sandbox and look at its item list. Record one actual item name and its type for each of the three jobs, if present. A small sandbox may not contain all three; record “not present” rather than creating an item to fill the gap.

Without access, use the fictional list throughout this guide. It lets you practice reading the map; it does not establish that you can navigate a live workspace. The live route below is a proposed exercise, not a walkthrough tested in a Fabric tenant for this draft.

Our first useful observation is a modest one: several kinds of work belong to the same platform. Now we need an address for the items we found.

[Topic overview](README.md) · [Supporting research](research/02.01-enter-the-fabric-world.md)
