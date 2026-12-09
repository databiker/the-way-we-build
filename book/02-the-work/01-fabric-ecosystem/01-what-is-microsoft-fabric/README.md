# What is Microsoft Fabric?

**Guide ID:** 02.01

**Status:** Illustrated draft

“How many customers cancelled last month?”

In your [first assignment](../../../01-the-worker/04-working-with-an-agent/08-your-first-assignment/), you could check a local result for yourself. Now a colleague hands you a chart. Where would you look to check the number behind one bar?

![One workbench shows four jobs in Microsoft Fabric. A pipeline brings in customer records, a lakehouse stores them, a notebook prepares and analyzes them, and a report shows results.](02.01-microsoft-fabric.png)

**Microsoft Fabric** is a cloud platform that brings together tools for collecting, storing, preparing, analyzing and reporting on data. Follow the blue customer card across the bench. It turns up in the tray, in the drawer, on the notebook page and beside the chart. Those tools can work with the same data. [Microsoft’s overview of Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview)

A team can give each piece of work a name. Fabric calls each named object an **item**. Here are four fictional items our team uses for the cancellation question. [Microsoft’s guide to Fabric terms](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology)

| Item name | Type | Job in this example |
| --- | --- | --- |
| `CustomerLanding` | Pipeline | Run a step that copies customer records into Fabric. |
| `CustomerData` | Lakehouse | Keep the records in a table. |
| `PrepareCustomers` | Notebook | Run code to check cancellation dates and flag duplicate records. |
| `CustomerOverview` | Report | Show the number of customers who cancelled each month. |

Suppose one customer appears twice in the incoming records. Which two items would you inspect to find both entries and see how the team handled them?

Start with the table in **CustomerData**. Then check the code in **PrepareCustomers**. Flagging a duplicate still leaves a question for the report. Did that customer count once or twice? You would need to check the calculation behind **CustomerOverview** to find out.

The bench shows what each item can do. The names alone tell us neither how the team connected the items nor whether the count is right.

Fabric brings these jobs together on one platform. To find our team’s own copy of `CustomerData`, we first need to know [which organization’s Fabric environment we’re in](../02-what-is-a-fabric-tenant/).

[Topic overview](../README.md) · [Supporting research](research.md)
