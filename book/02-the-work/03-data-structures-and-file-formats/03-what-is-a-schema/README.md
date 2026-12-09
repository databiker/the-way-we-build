# What is a schema?

**Guide ID:** 02.20

**Status:** Illustrated draft

Yesterday your report showed Summit Coffee in the East region. Today the customer table is empty. Can the report still find the column called `Region`?

![A folder labelled dbo groups Customers and BusinessCustomers. An arrow leads from BusinessCustomers to its three text columns. The example values are C103 for CustomerId, Summit Coffee for CustomerName and East for Region.](02.20-schema.png)

**Yes, if only the rows disappeared.** Cover the gold strip on the right. You’ve hidden every value from Summit Coffee’s row. You can still read the [column names and data types](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer#table-overview-preview) in blue. They’re part of the **table schema**, the description of how each row is laid out.

Now look at the tab on the left. In a Fabric lakehouse with schemas enabled, a [**schema** can also mean a named group of tables](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-schemas#store-tables-in-lakehouse-schemas). The folder stands for that group, also called a *namespace*. Read `dbo.BusinessCustomers` in two parts. The default group is `dbo`. Within it, the report needs `BusinessCustomers`, the list that includes Summit Coffee.

## What would break the report?

Suppose every row comes back, but the supplier renames `Region` to `Territory`. East is still there. A query asking that table for `Region` will now [fail to find the column](https://learn.microsoft.com/en-us/sql/relational-databases/errors-events/mssqlserver-207-database-engine-error?view=sql-server-ver17#explanation).

That’s why the table schema serves as an **interface**. It spells out what the supplier provides and what the report can ask for. If a report comes back empty, check the rows. If it says a column is missing, check the table name and compare the query with the column definitions.

Look at `CustomerId` again. Why might you keep it as text even if the next customer’s ID looks like a number? That’s a question about [data types](../04-what-is-a-data-type/).

[Topic overview](../README.md) · [Supporting research](research.md)
