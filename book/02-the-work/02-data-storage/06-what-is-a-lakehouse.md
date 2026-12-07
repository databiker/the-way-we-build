# What is a lakehouse?

**Guide ID:** 02.04

**Status:** Draft manuscript

We have an address for `CustomerData`. Now we need to distinguish the data we can see there from the place it is actually held.

A Fabric lakehouse has two areas: **Files** and **Tables**. Which one should we open for customer records?

A Fabric **lakehouse** is an item for storing and working with files and analytical tables, backed by OneLake. Apache Spark is an engine for processing that data with code; we will use it in the notebooks and compute topic. Here we will inspect the lakehouse and read a small table. [Fabric lakehouse overview](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview)

Extend the fictional `CustomerPractice` workspace from the preceding storage guides with these practice entries:

| Place in `CustomerData` | Entry | What the practice record tells us |
| --- | --- | --- |
| Files | `incoming/customers.csv` | A text file containing customer records separated into columns. |
| Tables | `dbo.Customers` | A customer table available for inspection. |
| Tables | `dbo.CustomersSnapshot` | A separate copy of the customer table made earlier for comparison. |

The names and records in this guide are invented. In a live exercise, ask the training organizer for an existing lakehouse with a small synthetic customer table, an existing shortcut to it and a separately stored copy. Ask them to identify the actual names and confirm read access through the lakehouse and its SQL analytics endpoint. Use the paper example if these are unavailable; creating or repairing the setup belongs to later work. This live route has not been tested in a Fabric tenant for this draft.

In the Lakehouse explorer, expand **Files** and **Tables**. Tables may be grouped under a named **schema**, such as `dbo`; here that means a namespace grouping tables. Select the supplied customer table to preview rows and columns. A CSV file can also look tabular in a preview, but that alone does not make it a registered lakehouse table. [Navigate the Lakehouse explorer — Tables and Files](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer)

Fabric also supplies a **SQL analytics endpoint** for the lakehouse. Think of it as another way to ask questions of its analytical tables, stored in a format called **Delta Lake**, using SQL, a language for working with tables. The data structures and file formats topic looks behind that format. The endpoint is read-only for the underlying table data: we can query it, but cannot insert, update or delete those rows through this endpoint. Files do not all become SQL tables merely by appearing in the lakehouse. [Lakehouse SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)

Find the endpoint in the workspace item list; it shares the lakehouse's name but has a different item type. Open it and locate the supplied table. Record the lakehouse name, the Files entry, the table's schema and name, and the endpoint name. If the table is missing or access fails, record the stopping point and ask the organizer to confirm the setup. We will not fix permissions here.

On paper, the answers are `CustomerData`, `incoming/customers.csv`, `dbo.Customers` and the `CustomerData` SQL analytics endpoint. We have found two ways to inspect table data. Neither tells us yet what one customer row means or whether the table is stored here.

[Topic overview](README.md) · [Supporting research](research/02.04-find-the-customer-data.md)
