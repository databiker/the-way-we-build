# What is a table?

**Guide ID:** 02.05

**Status:** Illustrated draft

Summit Coffee needs help. Should you send the request to the East team or the West team?

![A ledger shows three companies. The blue row for C103, Summit Coffee, meets the gold Region column at East. C101, Alder Bikes, and C102, Harbor Tools, both show West.](02.05-table.png)

A **[table](https://learn.microsoft.com/en-us/sql/relational-databases/tables/tables?view=sql-server-ver17)** organizes records in rows and columns. This one is a separate practice list called `dbo.BusinessCustomers`. The earlier `dbo.Customers` list gave us Ava’s name and number. This one tells us which team serves each business.

Find **Summit Coffee**. Read across the blue **row** to see the details that belong together in one record. The customer number is C103. The last entry says East.

How do you know East means the service region? Look up the gold **column** to its heading, `Region`. Every entry down that column answers the same question for a different business. The circled **cell** is where the row and column meet. Send the request to **East**.

Now try the lookup in reverse. Which company does West serve? There are two answers. Follow each West back across its own row to find Alder Bikes and Harbor Tools.

## What would a count tell you?

The person who supplied this list says each row represents one business and all three columns hold text. Imagine asking the SQL analytics endpoint to count the rows in the picture.

```sql
SELECT COUNT(*) AS [RowCount]
FROM dbo.BusinessCustomers;
```

[`COUNT(*)` counts every data row](https://learn.microsoft.com/en-us/sql/t-sql/functions/count-transact-sql?view=sql-server-ver17), including repeats. `AS [RowCount]` gives the answer a label. You’d get **3**. The headings describe the columns, so they don’t add a fourth record.

Imagine someone copied the Harbor Tools row into the list a second time. You’d get **4** rows, but West would still serve just two businesses. Knowing what one row should represent lets you spot the extra record.

If you have an approved training lakehouse, compare the names and types in its [table overview](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer#table-overview-preview) with the supplier’s description. The preview may show only part of the table. Use the read-only query above only if your organizer confirms the table name and your access to it through the Fabric SQL analytics endpoint. Otherwise, stay with the picture. Record the count and time. A live list can change, and there’s nothing to reset.

What tells a tool to expect text in `CustomerId` before it sees C103? That’s part of the table’s [schema](../03-what-is-a-schema/).

[Topic overview](../README.md) · [Supporting research](research.md)
