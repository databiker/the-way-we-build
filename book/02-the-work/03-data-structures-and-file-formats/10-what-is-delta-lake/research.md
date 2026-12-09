# Research · What is Delta Lake?

[Guide 02.15](README.md)

## Evidence

Checked 2026-12-09.

- Microsoft Learn, [Delta Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/delta-lake-overview#what-is-delta-lake) (2026-06-05), “What is Delta Lake?”, and [Lakehouse and Delta Lake tables](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables#what-are-delta-lake-tables) (2026-08-04), introduction and “What are Delta Lake tables?”. The open format combines Parquet data files and a transaction log. Delta Lake is the default table format for Fabric lakehouses. A lakehouse can also contain ordinary files.
- Delta Lake project, [Delta Transaction Log Protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#overview), master, “Overview”, “Delta Table Specification”, [“Delta Log Entries”](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#delta-log-entries) and [“Add File and Remove File”](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#add-file-and-remove-file). A writer first writes data files. A commit makes a set of changes visible together as one version. Readers use the log to select the files for a consistent snapshot. The diagram shows additions to one table, with no row deletions. The log also covers table metadata. The right page shows computed totals, and the slips summarize the sales in each file.
- Delta Lake project, [Concurrency control](https://docs.delta.io/concurrency-control/), opening guarantees and “Optimistic concurrency control”, Apache Spark connector. A job keeps a consistent snapshot during concurrent changes. A writer stages files, checks for conflicts and commits the changes if successful. The example assumes completed files are readable in storage, successful commits and a single query reading the table directly. It makes no promise about separate queries sharing a snapshot or the timing of a dashboard refresh.
- Worked example, checked with Python 3.12.16. A holds the [previous three sales](../09-what-is-a-parquet-file/) of $20, $30 and $40. Adding B ($10) and C ($25) together yields committed totals of $90 and $125. Committing B first and C separately adds a possible $100 result in between. The shop chooses the transaction boundaries. The check covers the arithmetic only. No Fabric job ran.
