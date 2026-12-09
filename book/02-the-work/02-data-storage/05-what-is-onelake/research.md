# Research · What is OneLake?

[Guide 02.03](README.md) · Verified 2026-12-09 in Microsoft Learn for the Fabric web service. The address and access example are fictional. No tenant was tested.

- **Who provides the lake?** Microsoft, [What is OneLake?](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview#unified-data-storage), updated 2026-08-23, introduction, “Unified data storage” and “Centrally managed with distributed ownership”. Fabric supplies one lake per tenant on Azure Data Lake Storage without separate provisioning. Workspaces organize items such as lakehouses and distribute administration. “ADLS Gen2 APIs and SDKs” describes the corresponding container and folder view. The shoreline represents logical organization, not one physical region.
- **What can a colleague read?** The same overview, “Security” and “Shortcuts”, and Microsoft, [Roles in workspaces](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces#microsoft-fabric-workspace-roles), updated 2026-08-18, introduction and workspace roles matrix. Access depends on roles and grants. A shared tenant alone establishes neither access nor source location. A shortcut can point outside the lake.
- **What belongs to the item?** Microsoft, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), updated 2026-11-09, introduction, “Tables”, “Table and file views” and “Files”. Selecting a lakehouse exposes two areas. Underlying table files are distinct from the Files area. The picture places the example originals and prepared table locally. Tracing references comes later.

The refresh confirms the previous scope. Guide 02.04 can continue from the CustomerPractice workspace and CustomerData lakehouse.
