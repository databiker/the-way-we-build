# Research · What is a Fabric capacity?

[Guide 02.17](README.md)

## Evidence

Checked Microsoft Learn on 2026-12-09 for the Fabric cloud service. This example uses a provisioned Fabric capacity and ordinary Power BI report queries that consume its resources.

- Microsoft, [Understand Microsoft Fabric licenses and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses) (2026-08-05), “Capacity” and “Workspace”. A capacity within a tenant has a size measured in capacity units. Workspaces group items and can be assigned to the same capacity. The example assumes suitable licenses and a compatible destination capacity.
- Microsoft, [Fabric operations](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-operations) (2026-10-23), opening explanation of interactive operations and “Power BI”, row “Interactive query”. A report selection can trigger a query. Here each report and the model it queries run in the same workspace.
- Microsoft, [Understand the Fabric capacity throttling policy](https://learn.microsoft.com/en-us/fabric/enterprise/throttling) (2026-08-14), introduction, “Smoothing”, “Throttle triggers and throttle stages” and “In-flight operations aren’t throttled”. Accounting spreads demand over time. Sustained excess can first delay and later reject new interactive requests across a capacity. The dial is illustrative. It depicts neither an instantaneous threshold nor a diagnosis. Separate capacities isolate this limit for independent workloads. Cross-capacity dependencies and separately billed operations fall outside the example.
- Microsoft, [What is OneLake?](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview) (2026-08-23), “Unified data storage” and “Open table format interoperability”, and [Permission model](https://learn.microsoft.com/en-us/fabric/security/permission-model) (2026-03-31), “Workspace roles” and “Item permissions”. OneLake stores the example’s local lakehouse data. Workspace roles are scoped to one workspace. Separate item grants are possible.

Northwind and Maya continue the fictional case in 02.16. No report latency was measured. The facts support that guide’s separation of access and compute. No prerequisite changes are needed.
