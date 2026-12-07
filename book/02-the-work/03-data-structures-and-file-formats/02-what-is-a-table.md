# What is a table?

**Guide ID:** 02.05

**Status:** Draft manuscript

A table has three rows. Does that mean it represents three customers? That depends on what each row represents.

A **table** organizes records into rows and columns. For this example, the source owner has supplied this description: one row represents one customer, identified by `CustomerId`, with their current name and region. All three columns contain text.

| CustomerId | CustomerName | Region |
| --- | --- | --- |
| C101 | Alder Bikes | West |
| C102 | Harbor Tools | West |
| C103 | Summit Coffee | East |

The table's **schema** also means its structure: column names and data types. We have met the same word in two contexts. `dbo` is the namespace containing the table; the three text columns describe the structure of the rows. A data type tells a tool what kind of value to expect. A customer's identifier stays text here, even though part of it looks numeric.

Point to the column that identifies a customer and the value for Harbor Tools' region. You should find `CustomerId` and West. Count the displayed rows: three. The source description establishes what each row represents in this example. A real table might instead contain one row per order or one row per customer per month; the name `Customers` cannot establish that by itself.

In the training lakehouse, inspect the supplied table's columns and types in its details, and compare them with the organizer's description of a row. Record any uncertainty. Previewed rows are a sample, so use a query to count the table's rows rather than counting only what fits on screen.

In the SQL analytics endpoint, open a new SQL query and run this against the supplied table:

```sql
SELECT COUNT(*) AS [RowCount]
FROM [dbo].[Customers];
```

`FROM` names the table, `COUNT(*)` counts its rows and `AS [RowCount]` labels the answer. The brackets surround names. Replace `dbo` and `Customers` with the confirmed schema and table names from your endpoint. Do not paste a lakehouse storage path into this query. On paper, the result for the three-row example is `RowCount = 3`. In a sandbox, record the actual count and the time you ran it; three is not a required live result.

That number counts rows, not necessarily distinct customers. It does not prove uniqueness, completeness or an explanation of churn. Even our fictional customer list lacks the history and agreed definition needed to decide who has left.

Behind this grid, **Delta Lake** stores table data in Parquet files, a format designed for column-based storage, together with a transaction log that records committed changes. The table is more than whichever files happen to be visible in a folder: the log helps readers interpret its state. We do not need to inspect or edit those files to read the table. [Delta Lake FAQ — storage format](https://docs.delta.io/delta-faq/#what-format-does-delta-lake-use-to-store-data)

We can now describe the rows, inspect their structure and count them. But a familiar table name and a plausible count are still not an address for the source.

[Topic overview](README.md) · [Supporting research](../02-data-storage/research/02.04-find-the-customer-data.md)
