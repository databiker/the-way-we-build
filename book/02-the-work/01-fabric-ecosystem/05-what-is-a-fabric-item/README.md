# What is a Fabric item?

**Guide ID:** 02.18

**Status:** Illustrated draft

Maya wants Leo to check the code that looks for duplicate customers. She tells him to look in the Customers workspace. Which of these five things should he open?

![The Customers ledger lists five items. A red ribbon marks PrepareCustomers, the notebook for running code. Other rows pair CustomerData with Lakehouse, DailyLoad with Pipeline, CustomerMetrics with Semantic model and CustomerBrief with Org app.](02.18-fabric-item.png)

A [Fabric item](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology#item) is one object in a workspace. The brass plate names the workspace. Each row in the ledger describes a separate item.

Follow the ribbon across the page. **PrepareCustomers** is the name the team chose. **Notebook** is the type. It tells Leo he can expect a place to read and run code. The name tells him which notebook Maya means. Fabric also gives the item [its own ID](https://learn.microsoft.com/en-us/rest/api/fabric/core/items/list-items?tabs=HTTP), separate from its name.

What if Leo wants to see the records that the code checks? Look one row up. **CustomerData** is a [lakehouse](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology#lakehouse), where the team stores files and tables. The gears below the notebook mark **DailyLoad**, a [pipeline](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology#pipeline) that coordinates tasks such as copying records and then running a check.

The abacus and the folder answer two different questions. How does the team calculate the cancellation rate? Its [semantic model](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology#semantic-model), **CustomerMetrics**, defines that calculation for reports. Where can colleagues read the reports together? The team has packaged them in **CustomerBrief**, an [org app](https://learn.microsoft.com/en-us/power-bi/explore-reports/org-app-items).

## Find one existing item

If you already have access to a populated Fabric workspace, try this in the web browser. The names in the picture belong to our example.

1. Open the workspace and check its name in the header.
2. Choose [list view](https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces#workspace-layout) on the toolbar. Find an item in the list, opening a folder if needed.
3. Read the name and type on the same row. Could you tell a colleague where to find it?

Maya’s directions would be “In Customers, look for the notebook called PrepareCustomers.” The **Job** column is our explanation. You won’t need to find that column in Fabric. Stop once you can identify an item. If the list is empty or unavailable, use the ribbon row instead. Nothing needs to be created, run or cleaned up.

Now go back to the little file box. You can name the lakehouse that holds the files. [How does a storage service keep a file?](../../02-data-storage/01-what-is-blob-storage/)

[Topic overview](../README.md) · [Supporting research](research.md)
