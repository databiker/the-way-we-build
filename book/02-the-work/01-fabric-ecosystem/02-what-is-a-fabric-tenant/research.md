# Research · What is a Fabric tenant?

[Guide 02.16](README.md)

## Evidence

Checked Microsoft Learn on 2026-12-09 for the Fabric cloud service and Microsoft Entra ID.

- Microsoft, [Microsoft Fabric terminology](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology) (2026-07-08), “Tenant” and “Workspace”, and [What is Microsoft Entra?](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra) (2026-06-18), “Microsoft Entra ID”. A Fabric instance aligns with an Entra tenant. Entra ID authenticates users. A workspace groups items within Fabric.
- Microsoft, [Understand Microsoft Fabric licenses and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses) (2026-08-05), opening deployment examples, “Tenant”, “Capacity” and “Workspaces”. An organization can use multiple tenants. A tenant can have several pools of computing resources. Multiple workspaces can use one pool. The example assumes two workspaces assigned to one Fabric capacity, with appropriate licenses.
- Microsoft, [About tenant settings](https://learn.microsoft.com/en-us/fabric/admin/about-tenant-settings) (2026-09-29), introduction and “How to use the tenant settings”. Administrators can make features available across an organization or to particular groups. Feature availability alone does not establish data access.
- Microsoft, [Permission model](https://learn.microsoft.com/en-us/fabric/security/permission-model) (2026-03-31), “Workspace roles”, “Item permissions” and examples 1–2. Roles apply within their assigned workspace. Individual items may be shared separately. A locked workspace alone cannot establish that every item is inaccessible.

Northwind and Maya are fictional. No tenant was inspected. The example uses the lakehouse name from 02.01. The later PracticeCo exercise has a different tenant and workspace, so the same name cannot establish identity across examples. No change to that exercise is required.
