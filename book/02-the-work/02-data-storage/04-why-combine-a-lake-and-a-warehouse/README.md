# Why combine a lake and a warehouse?

**Guide ID:** 02.10

**Status:** Illustrated draft

Three cancellation notices arrived in May. The [warehouse report](../03-what-is-a-data-warehouse/) says two customers left. Did someone lose a notice?

![One lakehouse holds three original notices, two for Ava (17) and one for Mia (42). Matching repeats gives one row per departing customer in a prepared table. A SQL count gives two departures in May.](02.10-lakehouse.png)

Start at the left. The team kept all three files just as they arrived. Both gold slips carry Ava’s customer number, **17**. The team checked that the second notice was a repeat of the first.

Now look at the gold row in the ledger. For this table, the team chose to list each customer who left in May once. Ava gets one row and Mia gets one. An analyst can use SQL to count the rows. **All three notices are accounted for, and the report is right.**

A [Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview) brings those two jobs together. It lets the team keep original files as in a lake and query prepared tables as in a warehouse. The analyst can [query the very table the team prepared](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview#lakehouse-sql-analytics-endpoint) without copying it into a separate warehouse.

Fabric uses a table format called [Delta Lake](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables#what-are-delta-lake-tables) by default. It lets readers see a consistent version of a table as it changes. The team still decides how to handle repeat notices.

If someone asks whether Ava’s notice came through twice, the prepared table alone can’t tell you. That’s why the team kept the files. [Where does Fabric store both?](../05-what-is-onelake/)

[Topic overview](../README.md) · [Supporting research](research.md)
