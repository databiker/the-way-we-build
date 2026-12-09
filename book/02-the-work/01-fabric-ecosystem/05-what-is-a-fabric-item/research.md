# Research · What is a Fabric item?

[Guide 02.18](README.md)

## Evidence

Checked Microsoft Learn on 2026-12-09 for the Fabric web service.

- [Microsoft Fabric terminology](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology) (2026-07-08), entries Item, Workspace, Lakehouse, Notebook, Pipeline and Semantic model. A workspace groups individual objects. Lakehouses hold files and tables, notebooks support code, Data Factory pipelines coordinate work and semantic models define measures and relationships for reports. The ledger gives one job per type. It does not document dependencies or execution.
- [Items – List Items](https://learn.microsoft.com/en-us/rest/api/fabric/core/items/list-items?tabs=HTTP), Fabric Core REST v1, first sample response. The lakehouse and notebook have distinct IDs, names and types under one workspace ID. The name and type are human clues, with no claim of global uniqueness.
- [Get started with org apps](https://learn.microsoft.com/en-us/power-bi/explore-reports/org-app-items), introduction and “What are org apps?” An org app is a Fabric item that can package reports. Workspace apps coexist separately. This example makes no assumption that every workspace contains an app or that every reader can create one.
- [Workspaces in Microsoft Fabric and Power BI](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces#workspace-layout) (2026-11-18), Workspace layout and List view. The header identifies the workspace. The toolbar selects the view and the list includes items and folders. The reader needs visibility of an existing item. The fictional ledger is a worked comparison, not a UI capture. No tenant exercise was run.

The evidence supports the outline and specifies the app type. No neighboring scope changes.
