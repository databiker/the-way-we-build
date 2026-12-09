# Research · What is a workspace?

[Guide 02.02](README.md)

## Evidence

Checked 2026-12-09 against Microsoft Learn for the Fabric web service. Northwind, the assignments and the duplicate check are fictional. No tenant was accessed.

- Microsoft, [Workspaces in Microsoft Fabric and Power BI](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces#workspace-layout), updated 2026-11-18, introduction, “Workspace layout” and “List view”. A workspace groups items for collaboration. Its header identifies the workspace and the list shows items and folders. The shelf illustrates membership only. It cannot establish connections, storage layout or the cause of a reporting error.
- Microsoft, [Roles in workspaces in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces), updated 2026-08-18, capability table rows for reading and writing notebooks and the note on notebook operations. Viewer permits reading a notebook. Contributor also permits writing it. Assume only the stated roles, an enabled workspace and ordinary editable notebook. No conclusion about access to all underlying data or permission to run the code follows from this comparison.
- Microsoft, [Understand Microsoft Fabric licenses and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#core-building-blocks), “Tenant”, “Capacity” and “Workspace”. Northwind identifies the environment, capacity supplies compute and the workspace groups the items. See also [02.17](../03-what-is-a-fabric-capacity/research.md).

The move from the separate PracticeCo exercise to Northwind keeps the scope of 02.02 and carries forward [02.01’s item names](../01-what-is-microsoft-fabric/). The reader can locate the notebook in the illustration without an account. Live item discovery belongs to [02.18](../05-what-is-a-fabric-item/).
