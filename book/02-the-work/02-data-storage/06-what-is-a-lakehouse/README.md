# What is a lakehouse?

**Guide ID:** 02.04

**Status:** Illustrated draft

Inside `CustomerData`, you can open a file of customer records and a table of customers. Both show names in neat columns. How do you tell which one you’re looking at?

![Lake and Warehouse signs point to one cabin on the water. From bottom to top, Bronze keeps data as received, Silver holds cleaned data and Gold is ready for business use.](02.04-lakehouse.png)

Follow the two signs to the same cabin. A **[Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview)** is a workspace item where you can keep files as they arrive and work with tables you can query like those in a warehouse. OneLake provides the storage.

Read the cabin from the bottom up. Imagine the team keeps all three May cancellation notices (**Bronze**), checks the customer numbers and marks Ava’s repeat notice (**Silver**), then prepares a table with one row for each of the two customers who left (**Gold**).

Those labels describe [how far the team has prepared the data](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture). The team chooses the steps and does the work. Fabric doesn’t automatically clean a file when you put it in a lakehouse.

Now look at two entries in our fictional `CustomerPractice` workspace. In the [Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer) for `CustomerData`, **Files** and **Tables** tell you what you’re opening.

| Where you look | What you find |
| --- | --- |
| **Files** → `incoming` → `customers.csv` | A text file. Commas separate the values, so Fabric can display them in columns. |
| **Tables** → `dbo` → `Customers` | A table Fabric recognizes by name. Here `dbo` is a group of tables called a *schema*. |

Could the team receive a table straight from another system and keep it unchanged? Yes. It would be **Bronze** even though you’d find it under **Tables**.

There’s one more clue to check. A table can appear here through a **shortcut**, a link to data stored elsewhere. Look in the entry’s [properties for **Shortcut Type**](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/create-onelake-shortcut). Seeing that field tells you you’re following a link. A preview alone can’t tell you where the data lives.

If you want to ask a question about `dbo.Customers` using SQL, [where do you go next?](../07-what-is-a-sql-analytics-endpoint/)

[Topic overview](../README.md) · [Supporting research](research.md)
