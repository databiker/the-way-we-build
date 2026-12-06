# Find the customer data

**Status:** Draft manuscript

We have an address for `CustomerData`. Now we need to distinguish the data we can see there from the place it is actually held.

### 02.04 · What is a lakehouse?

We know why a lakehouse combines flexible storage with analytical tables. Now our engineer opens the Fabric Lakehouse item. There are two areas: **Files** and **Tables**. Which one should we open for customer records?

Picture a storehouse with incoming crates and organized ledgers. The picture helps us distinguish data as it arrived from data arranged for analysis. In Fabric, a **lakehouse** is an item where we can store and work with files and analytical tables, backed by OneLake. Apache Spark is an engine for processing that data with code; we will use it in Chapter 6. Here we will inspect the lakehouse and read a small table. [Fabric lakehouse overview](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview)

Extend the fictional `CustomerPractice` workspace from the previous section with these practice entries:

| Place in `CustomerData` | Entry | What the practice record tells us |
| --- | --- | --- |
| Files | `incoming/customers.csv` | A text file containing customer records separated into columns. |
| Tables | `dbo.Customers` | A customer table available for inspection. |
| Tables | `dbo.CustomersSnapshot` | A separate copy of the customer table made earlier for comparison. |

The names and records in this section are invented. In a live exercise, ask the training organizer for an existing lakehouse with a small synthetic customer table, an existing shortcut to it and a separately stored copy. Ask them to identify the actual names and confirm read access through the lakehouse and its SQL analytics endpoint. Use the paper example if these are unavailable; creating or repairing the setup belongs to later work. This live route has not been tested in a Fabric tenant for this draft.

In the Lakehouse explorer, expand **Files** and **Tables**. Tables may be grouped under a named **schema**, such as `dbo`; here that means a namespace grouping tables. Select the supplied customer table to preview rows and columns. A CSV file can also look tabular in a preview, but that alone does not make it a registered lakehouse table. [Navigate the Lakehouse explorer — Tables and Files](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer)

Fabric also supplies a **SQL analytics endpoint** for the lakehouse. Think of it as another way to ask questions of its analytical tables, stored in a format called **Delta Lake**, using SQL, a language for working with tables. We will look behind that format in the next lesson. The endpoint is read-only for the underlying table data: we can query it, but cannot insert, update or delete those rows through this endpoint. Files do not all become SQL tables merely by appearing in the lakehouse. [Lakehouse SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)

Find the endpoint in the workspace item list; it shares the lakehouse's name but has a different item type. Open it and locate the supplied table. Record the lakehouse name, the Files entry, the table's schema and name, and the endpoint name. If the table is missing or access fails, record the stopping point and ask the organizer to confirm the setup. We will not fix permissions here.

On paper, the answers are `CustomerData`, `incoming/customers.csv`, `dbo.Customers` and the `CustomerData` SQL analytics endpoint. We have found two ways to inspect table data. Neither tells us yet what one customer row means or whether the table is stored here.

### 02.05 · What is a table?

The table opens. Our engineer sees three rows. “Three customers,” they say. That is the intended meaning in our practice record, but how would we know?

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

### 02.06 · What is a shortcut?

Our engineer finds a shortcut symbol beside `Customers`. The table appears inside `CustomerData`, yet another team maintains the records.

Picture a doorway from our storehouse to another team's stockroom. It lets us reach what is there without building a second stockroom. In the software, a **OneLake shortcut** is a reference to another storage location. The **shortcut path** is where it appears; the **target path** is the location it points to. Supported targets include locations inside OneLake and external storage such as Azure Data Lake Storage Gen2 and Amazon S3. A lakehouse can recognize a shortcut to a supported Delta table in its Tables area as a table. [OneLake shortcuts — paths and targets](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts) · [Shortcuts in a lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-shortcuts)

Here are the fictional details for the table we just counted. Both workspaces belong to `PracticeCo`:

| Detail | Practice value |
| --- | --- |
| Consuming workspace and lakehouse | `CustomerPractice` / `CustomerData` |
| Shortcut name and location within that lakehouse | `Customers` at `Tables/dbo/Customers` |
| Target workspace and lakehouse | `CustomerSource` / `SharedCustomerData` |
| Target location within that lakehouse | `Tables/dbo/Customers` |
| Separate copied table in the consuming lakehouse | `Tables/dbo/CustomersSnapshot` |

These are readable location records, not URLs to paste into a connection dialog. Notice that the two paths ending in `Tables/dbo/Customers` belong to different lakehouses. Keep the workspace and item with the path so that a teammate can distinguish them.

In the live sandbox, inspect the existing shortcut. In the Lakehouse explorer, open its **…** menu and choose **Manage shortcut** to view the target details. Record the consuming workspace, lakehouse and shortcut location, then the target workspace, item and path. Compare them with the organizer's source record. If your permissions or interface do not expose the details, ask for a read-only target record and label what you could not inspect yourself. Leave the shortcut unchanged. [OneLake quickstart — inspect an existing shortcut](https://learn.microsoft.com/en-us/fabric/onelake/quickstart-get-data#reuse-the-data-with-a-shortcut-from-a-second-lakehouse)

Now compare the reference with the separate copy. In our paper example, the owner copied the original three rows into `CustomersSnapshot`. At that moment both tables returned three. Later, the source owner adds customer C104, Willow Books, in the West region. The copied table is left unchanged. Assume a subsequent read through the shortcut sees that committed source update:

| Evidence in the constructed example | Through `Customers` shortcut | Separate `CustomersSnapshot` copy |
| --- | --- | --- |
| Initial row count | 3 | 3 |
| Row count after the source addition | 4 | 3 |
| Location supplying the rows | The target in `SharedCustomerData` | Separate stored data in `CustomerData` |

Explain why the two counts diverge. The shortcut references the source; the copy retains its earlier rows until something updates it. Equal counts at the start did not establish how either table obtained its data. The target record supplies the missing evidence. This is a constructed comparison, not an observed Fabric run or a promise about update latency.

If you have the prepared sandbox pair, inspect the copied table's location in its properties and count its rows with the same SQL pattern, using its actual name. Compare its location and count with the shortcut's target record and query result. Record whether the counts match; either result is useful. No source change is required, and matching counts alone do not prove identical contents or a shortcut relationship. The live evidence establishes only what you inspected and could read at that time.

The doorway has limits. A shortcut does not grant permission to its target, and a moved or deleted target can break the reference. A shortcut is also not an independent backup. External shortcut configurations may cache data, so the picture should not suggest that every read always goes straight to a remote source. We chose a same-tenant OneLake target for this exercise and leave access configuration to Chapter 3. [Shortcut behavior and caching](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts) · [Shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security)

Close the chapter by explaining the complete trace to a teammate, using your confirmed sandbox evidence or labeling the paper record as fictional: “In Fabric, workspace ___ contains lakehouse ___. Its customer table is exposed through shortcut ___, which points to ___ in workspace ___. The separate copy is stored at ___. I know the reference target from ___.” For the paper route, the consuming pair is `CustomerPractice` / `CustomerData`, the shortcut is `Customers`, and its target is `SharedCustomerData/Tables/dbo/Customers` in `CustomerSource`. The copy is `CustomerData/Tables/dbo/CustomersSnapshot`; the supplied shortcut details establish the reference.

That trace reaches the upstream table in this example. It does not establish how that upstream table was originally populated or whether it is suitable for answering the churn question. We have enough of the map to ask the next practical question: who can create this reference, and how do we prove the intended identity can read through it?

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
