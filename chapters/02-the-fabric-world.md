# Chapter 2 · The Fabric world

**Draft lesson outline.** The reader has completed a small local assignment with Copilot. Now a business leader wants to understand customer churn. Follow the data from its original location to a Fabric lakehouse and learn to explain what a shortcut references.

**Learner's question:** Where does the customer data live?

### 02.01 · What is Microsoft Fabric?

**Teaching point:** Fabric brings data and analytics workloads together on a shared platform.

**Definition:** It provides experiences for integrating, storing, processing, analyzing and consuming data, with OneLake as its shared storage foundation.

**Story example:** Think of a town with connected facilities: receiving, processing, analysis and storefronts.

**Practical check:** Open a sandbox workspace and locate the available data engineering, integration and consumption items.

**Takeaway:** Fabric is the world in which our data engineering work happens.

### 02.02 · What is a workspace?

**Teaching point:** A workspace is a collaborative container for Fabric items.

**Definition:** Workspaces organize related items and access; capacity supplies the resources that execute supported workloads. They are distinct concepts.

**Story example:** A building houses related activities; the power supply determines the resources available to run them.

**Practical check:** Identify a training workspace, its role assignments, its capacity and the items it contains. Do not change production settings.

**Takeaway:** A workspace organizes the work; capacity powers it.

### 02.03 · What is OneLake?

**Teaching point:** OneLake is Fabric's unified organizational data lake.

**Definition:** OneLake provides a shared storage foundation across Fabric, with logical organization by workspaces and items and support for open data formats.

**Story example:** Instead of every building having an isolated stockroom, related facilities can access a shared storage system according to permissions.

**Practical check:** Locate a lakehouse's files and tables in the OneLake hierarchy. Identify the owning workspace and item.

**Takeaway:** Shared storage does not mean unrestricted access.

### 02.04 · What is a lakehouse?

**Teaching point:** A lakehouse brings file storage and structured analytical tables together.

**Definition:** A Fabric lakehouse supports files and Delta tables, with Spark for engineering and a SQL analytics endpoint for querying supported tables.

**Story example:** A warehouse holds both raw crates and organized ledgers that engineers and analysts can work with.

**Practical check:** Open a training lakehouse. Identify Files, Tables and the SQL analytics endpoint; query a sample table.

**Takeaway:** A lakehouse is a place to store and work with data.

### 02.05 · What is a table?

**Teaching point:** Tables organize information into rows and columns.

**Definition:** A schema specifies the structure and types. Delta Lake adds transaction-log metadata and table-management capabilities to underlying data files.

**Story example:** A ledger has consistent columns for customer ID, name and region; each entry follows an agreed structure.

**Practical check:** Inspect the schema of a sample customer table and count rows. Identify what a single row represents.

**Takeaway:** A table is more than a folder of files: structure matters.

### 02.06 · What is a shortcut?

**Teaching point:** A OneLake shortcut references data stored somewhere else.

**Definition:** Rather than copying a dataset, a shortcut exposes an existing location through the destination item, subject to source support, permissions and authentication.

**Story example:** A doorway leads to a stockroom owned by another team. We can use its contents without building another stockroom.

**Practical check:** Identify a supported source and destination; compare the shortcut target with a physically copied table in a sandbox.

**Takeaway:** Reference data where appropriate; avoid unnecessary copies.

**Bridge to [Chapter 3](03-work-orders-and-identity.md).** Who can create that shortcut, and how do I prove it works?
