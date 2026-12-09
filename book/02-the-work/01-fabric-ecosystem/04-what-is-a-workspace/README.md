# What is a workspace?

**Guide ID:** 02.02

**Status:** Illustrated draft

Maya spots a possible mistake in the cancellation count. Where can she find the notebook that checks for duplicate customers? Can she fix it herself?

![The Customers workspace groups the CustomerOverview report, CustomerData lakehouse and PrepareCustomers notebook. Maya is a Viewer who can read the notebook. Leo is a Contributor who can edit it.](02.02-workspace.png)

A **workspace** is a place in Fabric where colleagues organize and work on related items. Look at the brass plate above the shelf. It names the whole workspace, **Customers**. Each label below it names just one item and gives its type in blue. In Fabric, the [workspace header and list view](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces#workspace-layout) make the same distinction.

Start at the chart on the left. That’s the report where Maya noticed the count. The drawer in the middle represents the lakehouse that holds the records. On the right, **PrepareCustomers** is the notebook where the team wrote the code that checks for duplicates. Seeing all three together tells Maya where to look. She still needs to check which code and records the report actually used.

Now look at the two name tags. Maya and Leo work in the same workspace but have different **workspace roles**. A role gives someone a set of permissions. With just the Viewer role, Maya can read the notebook and point out a mistake. Leo’s Contributor role lets him edit the code. [Microsoft’s workspace roles table](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces)

Suppose Leo asks Maya to send him the location of the code. Would “Northwind” be enough?

That identifies the [tenant](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#tenant), the organization’s Fabric environment. Naming the [capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#capacity) would tell Leo what supplies the computing power. Maya can be more specific.

> In Northwind, open the Customers workspace. Look for the notebook called PrepareCustomers.

“Notebook” gives Leo a type. “PrepareCustomers” gives him a name. How do they help him pick out [one Fabric item](../05-what-is-a-fabric-item/)?

[Topic overview](../README.md) · [Supporting research](research.md)
