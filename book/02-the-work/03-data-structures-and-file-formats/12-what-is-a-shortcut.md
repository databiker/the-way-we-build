# What is a shortcut?

**Guide ID:** 02.06

**Status:** Draft manuscript

The shortcut symbol beside `Customers` identifies a reference. The table appears inside `CustomerData`, yet another team maintains the records.

A **OneLake shortcut** is a reference to another storage location. The **shortcut path** is where it appears; the **target path** is the location it points to. Supported targets include locations inside OneLake and external storage such as Azure Data Lake Storage Gen2 and Amazon S3. A lakehouse can recognize a shortcut to a supported Delta table in its Tables area as a table. [OneLake shortcuts — paths and targets](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts) · [Shortcuts in a lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-shortcuts)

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

A shortcut does not grant permission to its target, and a moved or deleted target can break the reference. A shortcut is also not an independent backup. External shortcut configurations may cache data, so do not assume that every read always goes straight to a remote source. We chose a same-tenant OneLake target for this exercise and leave access configuration to the identity and permissions topic. [Shortcut behavior and caching](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts) · [Shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security)

Finish the storage trace by explaining the complete trace to a teammate, using your confirmed sandbox evidence or labeling the paper record as fictional: “In Fabric, workspace ___ contains lakehouse ___. Its customer table is exposed through shortcut ___, which points to ___ in workspace ___. The separate copy is stored at ___. I know the reference target from ___.” For the paper route, the consuming pair is `CustomerPractice` / `CustomerData`, the shortcut is `Customers`, and its target is `SharedCustomerData/Tables/dbo/Customers` in `CustomerSource`. The copy is `CustomerData/Tables/dbo/CustomersSnapshot`; the supplied shortcut details establish the reference.

That trace reaches the upstream table in this example. It does not establish how that upstream table was originally populated or whether it is suitable for answering the churn question. We have enough of the map to begin working with the data. The workshop will return to who can create a reference and how to verify the intended identity.

[Topic overview](README.md) · [Supporting research](../02-data-storage/research/02.04-find-the-customer-data.md)
