# Research · What is OneLake?

[Guide 02.03](README.md)

Verified 2026-12-05 against Microsoft's current Fabric web documentation. These are operational claims about Fabric as a service, not a pinned tenant build. Read the passages below; no live Fabric tenant was used. The named practice environment and item jobs are fictional teaching inputs.

- **Shared lake, organized ownership.** Microsoft, [What is OneLake?](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview), “Unified data storage” and “Centrally managed with distributed ownership”: one OneLake per Fabric tenant, logically organized through workspaces and data items. Limit: this does not mean all customer source data has already been ingested, all items are storage containers, or all users have access. The address table deliberately follows one data item rather than every Fabric item type.
- **Recognizing the lakehouse areas.** Microsoft, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), introduction, “Tables” and “Files” (page last updated 2026-11-09); [Quickstart: Get data into OneLake](https://learn.microsoft.com/en-us/fabric/onelake/create-lakehouse-onelake), “Create a lakehouse”: explorer exposes Files and Tables, backed by OneLake. Limit: this section identifies the areas only. Table structure, querying and shortcut targets belong to 02.04–02.06; shortcut creation and access verification belong to Chapter 3.

## Shared evidence

- [Enter the Fabric world](../../01-fabric-ecosystem/01-what-is-microsoft-fabric/research.md)
