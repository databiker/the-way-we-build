# What is a Fabric tenant?

**Guide ID:** 02.16

**Status:** Illustrated draft

Maya can open the Customers workspace at Northwind. Why can’t she open Payroll with the same account?

![The Northwind tenant surrounds two workspaces. Maya’s badge identifies her. Her key opens Customers, where CustomerData sits, while Payroll stays locked. One set of gears supplies computing power to both.](02.16-fabric-tenant.png)

The whole cabinet represents a **tenant**, an organization’s Fabric environment. Northwind’s administrators can choose which Fabric features to make available across that environment or to particular groups. A large organization might run separate tenants for different divisions. [Microsoft’s guide to tenants](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#tenant) · [Tenant settings](https://learn.microsoft.com/en-us/fabric/admin/about-tenant-settings)

**Who signed in?** Look at the badge. Northwind’s Fabric tenant is linked to a directory of identities. Microsoft Entra ID, the service that checks Maya’s identity when she signs in, recognizes her work account. [Fabric terminology](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology) · [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra#microsoft-entra-id)

**Which workspace can she open?** Follow the key. A **workspace** groups items a team works on together. In this example Maya has a role in Customers, where the team keeps its `CustomerData` lakehouse. That role gives her access to Customers alone. She has no role in Payroll. Someone could still share an individual report with her without giving her access to the whole workspace. [How Fabric permissions work](https://learn.microsoft.com/en-us/fabric/security/permission-model#workspace-roles)

Now follow the gears under both doors. The teams share one **capacity**, a pool of computing power that runs work for both. “Shared” here means the two teams use the same [Fabric capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#capacity).

Suppose Northwind moves Payroll to a different capacity in the same tenant and leaves all permissions unchanged. Which doors can Maya open?

Still just Customers. The tenant tells us whose Fabric environment we’re in. The [capacity](../03-what-is-a-fabric-capacity/) tells us what runs the work.

[Topic overview](../README.md) · [Supporting research](research.md)
