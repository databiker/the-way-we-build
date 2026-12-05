# Research · Enter the Fabric world

Verified 2026-12-05 against Microsoft's current Fabric web documentation. These are operational claims about Fabric as a service, not a pinned tenant build. Read the passages below; no live Fabric tenant was used. The named practice environment and item jobs are fictional teaching inputs.

## 02.01 · What is Microsoft Fabric?

- **Platform and activities.** Microsoft, [What is Microsoft Fabric?](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview), introduction and “Components of Microsoft Fabric”: integrates ingestion, preparation, analysis and reporting; delivered as a service with OneLake. Supports the platform explanation and the example's pipeline, notebook and report roles. Limit: item names and jobs do not demonstrate a working data flow. Do not imply GitHub Copilot gains Fabric access from the previous local exercise.

## 02.02 · What is a workspace?

- **Organization and navigation.** Microsoft, [Workspaces in Microsoft Fabric and Power BI](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces), introduction, “Workspace layout” and “Workspace settings”: workspaces collect items; the header and list expose names and types; administrators manage configuration, including capacity assignment. Limit: visible controls depend on role and the service UI. The exercise permits administrator confirmation and explicitly records unconfirmed details.
- **Roles and data access.** Microsoft, [Roles in workspaces in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces), introduction, capability table and shortcut footnote: Admin, Member, Contributor and Viewer differ in permitted actions; workspace visibility is not a universal data-read grant. Limit: identity selection and detailed permissions remain Chapter 3's work; no role changes are instructed here.
- **Capacity and tenant.** Microsoft, [Understand Microsoft Fabric licenses and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#core-building-blocks), “Tenant,” “Capacity” and “Workspaces”: a tenant contains capacities and workspaces; a capacity supplies compute and can support multiple workspaces. Limit: the power-supply analogy explains resource provision, not pricing, license entitlements or a one-capacity-per-workspace ownership model. No SKU recommendation or capacity purchase is needed for this exercise.

## 02.03 · What is OneLake?

- **Shared lake, organized ownership.** Microsoft, [What is OneLake?](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview), “Unified data storage” and “Centrally managed with distributed ownership”: one OneLake per Fabric tenant, logically organized through workspaces and data items. Limit: this does not mean all customer source data has already been ingested, all items are storage containers, or all users have access. The address table deliberately follows one data item rather than every Fabric item type.
- **Recognizing the lakehouse areas.** Microsoft, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), introduction, “Tables” and “Files” (page last updated 2026-11-09); [Quickstart: Get data into OneLake](https://learn.microsoft.com/en-us/fabric/onelake/create-lakehouse-onelake), “Create a lakehouse”: explorer exposes Files and Tables, backed by OneLake. Limit: this section identifies the areas only. Table structure, querying and shortcut targets belong to 02.04–02.06; shortcut creation and access verification belong to Chapter 3.

## Exercise and alignment limits

- The paper route has complete fictional inputs and expected matches. It checks concept recognition, not live navigation or data access. The live route requires a training organizer to supply an existing workspace and lakehouse with appropriate access. Neither route has been run in a Fabric tenant for this draft.
- The town, building and power supply illustrate connected activities, item organization and compute respectively. OneLake is explained literally as shared organizational storage. They do not describe literal deployment topology or authorization mechanics.
- Evidence supports the existing 02.01–02.03 brief without changing its scope. The preceding local test's evidence habit carries into locating real items; 02.04–02.06 retain lakehouse/table/shortcut mechanics. No dependent brief or reviewed manuscript requires alteration.
