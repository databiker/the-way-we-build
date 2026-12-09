# What does a transaction log tell us?

**Guide ID:** 02.24

**Status:** Illustrated draft

The shop has closed. The tills say $125. A colleague adds up the sales in every Parquet data file in the shop’s folder and gets **$160**. Where did the extra $35 come from?

![The Delta log adds A at version 0, then B and C at version 1. Version 2 removes B and C and adds D, which holds the same $10 and $25 sales. Both versions 1 and 2 total $125. All four files together total $160.](02.24-transaction-log.png)

In [Delta Lake](../10-what-is-delta-lake/), the **transaction log** records the changes each commit makes to the table. Each commit creates a numbered version. The table as it stands at that version is called a [**snapshot**](https://learn.microsoft.com/en-us/fabric/data-engineering/delta-lake-time-travel#understand-how-time-travel-works).

Follow the blue file, A. It holds $90 in sales. The log mentions it just once, when the shop creates the table at version 0. Version 1 adds the two closing sales in B and C. **A still counts.** To find the files for a snapshot, a Delta reader [applies the changes to the previous version](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#delta-log-entries).

Now follow the arrows. A maintenance job packs the same two sales into a single file, D. This is called [**compaction**](https://docs.delta.io/optimizations-oss/#compaction-bin-packing). In one commit the job removes B and C from the table and adds D. Version 2 uses A and D. Sales are still $125.

Look inside the folder. B and C [can stay in storage](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#add-file-and-remove-file) after they leave the table. Your colleague counted $10 and $25 once in B and C and again in D. **No version of the table ever held $160 in sales.**

## Can we still read version 1?

In Fabric, [time travel](https://learn.microsoft.com/en-us/fabric/data-engineering/delta-lake-time-travel#understand-retention-and-availability) lets you query an earlier snapshot without changing the current table. Delta needs enough of the log to work out which files belonged to version 1. It also needs the files themselves.

Suppose a [cleanup job](https://learn.microsoft.com/en-us/fabric/data-engineering/delta-lake-time-travel#understand-the-relationship-to-vacuum) deletes B and C after the shop’s retention period for old files expires. Your colleague’s folder total drops to $125. It now agrees with the table, even though the method is still wrong.

Version 1 may still appear in the table’s history. Every sale survives in A and D. Yet Delta can no longer read version 1, because its snapshot calls for A, B and C. **The very files that inflated the folder total were essential to reading the earlier version.**

[Topic overview](../README.md) · [Supporting research](research.md)
