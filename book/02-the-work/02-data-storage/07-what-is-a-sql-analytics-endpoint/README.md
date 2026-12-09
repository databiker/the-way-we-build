# What is a SQL analytics endpoint?

**Guide ID:** 02.19

**Status:** Illustrated draft

A cancellation notice gives you customer number 17. Whose name goes with it? In the `CustomerPractice` workspace, two entries say `CustomerData`. One is the lakehouse. The other is its SQL analytics endpoint. Which one takes your question?

![A SQL query asks for the name with ID 17 through a read-only window. In the lakehouse table dbo.Customers, 17 matches Ava and 42 matches Mia. An arrow leads from the highlighted row to the result, Ava.](02.19-sql-endpoint.png)

The window in the picture is the **[SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)**. Fabric creates it with the lakehouse and gives it the same name. It’s where you send a question written in SQL, a language for working with tables.

Read the question on the left one line at a time.

```sql
SELECT Name
FROM dbo.Customers
WHERE ID = 17
```

[`SELECT` asks for the name](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17). `FROM` names the table. `WHERE` keeps only rows that match customer number 17. Follow the blue arrow from the yellow row. You get **Ava** back.

Why didn’t the query check `customers.csv` too? That file sits under **Files**. The name `dbo.Customers` points to a [Delta table registered under **Tables**](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer#tables). Even if the file shows the same names, it’s a separate entry.

In this example, OneLake stores the table. The endpoint accepts the question, and [Fabric’s SQL engine](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint) does the work of finding the answer. You need permission to read the data, but you don’t need a second copy of the table.

What if Ava tells you her name is spelled wrong? The **Read only** sign applies to the [lakehouse rows](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint#what-you-can-do). You can check the spelling through this window. You can’t add, change or delete a row here.

The query worked because the table has a place for a name and a number. [What if the notice arrived as a photograph?](../../03-data-structures-and-file-formats/01-what-kinds-of-data-are-there/)

[Topic overview](../README.md) · [Supporting research](research.md)
