# What does a transaction log tell us?

**Guide ID:** 02.24

**Status:** Draft outline

Use a short sequence of committed Delta table changes to explain table versions and the Parquet data files that belong to a snapshot. Build on the [Delta Lake table-format introduction](../10-what-is-delta-lake/README.md), focusing here on how the transaction log tracks committed table state. Explain why reading every Parquet file in a directory is not equivalent to reading a Delta table, and why historical snapshots depend on retention of both log information and data files.

[Delta Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/delta-lake-overview) · [Time travel and retention](https://learn.microsoft.com/en-us/fabric/data-engineering/delta-lake-time-travel)

[Topic overview](../README.md) · [Supporting research](research.md)
