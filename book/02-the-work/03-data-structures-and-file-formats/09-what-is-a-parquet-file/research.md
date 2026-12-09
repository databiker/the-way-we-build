# Research · What is a Parquet file?

[Guide 02.14](README.md)

## Evidence

Checked 2026-12-09.

- Apache Parquet, [Overview](https://parquet.apache.org/docs/overview/) (2026-12-01), [Concepts](https://parquet.apache.org/docs/concepts/) and [File Format](https://parquet.apache.org/docs/file-format/) (both 2026-11-07). See “Row group”, “Column chunk” and the file layout with its reader instructions. Parquet is an open columnar file format. Each row group has a contiguous chunk for each column. The file metadata after the data locates those chunks. The picture shows one group of flat, populated rows.
- Apache Parquet, [parquet.thrift](https://github.com/apache/parquet-format/blob/master/src/main/thrift/parquet.thrift), `FileMetaData.schema` and `SchemaElement.name`, `type` and `logicalType`. A reader can recover field names and types from the file. The dollar signs illustrate how the shop displays amounts.
- Apache Parquet, [Encodings](https://parquet.apache.org/docs/file-format/data-pages/encodings/) (2026-11-07), “Dictionary Encoding”, and [Concepts](https://parquet.apache.org/docs/concepts/), “Page”. Repeated region labels can share a dictionary entry within a column chunk. Encoding and compression operate on pages. The picture’s compression benefit depends on the data and writer settings. Three rows illustrate the layout without demonstrating a size saving.
- [DuckDB](https://duckdb.org/), “Database anywhere”, and [Reading and Writing Parquet Files](https://duckdb.org/docs/2.0/data/parquet/overview#partial-reading), 2.0 LTS, “Partial Reading” and the `prefetch_strategy` parameter. The database can scan the columns a query uses, including those needed for filters, and skip others. This is a capability, not a count of bytes fetched. Prefetching can include a whole group.
- Delta Lake project, [Delta Transaction Protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#overview), “Overview” and “Delta Table Specification”. Readers use the transaction log to select the files for a table version. Microsoft Learn, [Delta Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/delta-lake-overview#what-is-delta-lake) (2026-06-05), “What is Delta Lake?”, distinguishes Parquet data files from that log.
- Local arithmetic check with Python 3.12.16 using the three sales transcribed from the [illustration](02.14-parquet.png). Summing all amounts gives $90. Keeping only West gives $60. Swapping the second and third region labels preserves the amounts and overall total but changes West’s total to $50. This checks the example only. No query runtime or file size was measured.
