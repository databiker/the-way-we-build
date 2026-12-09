# What is a Parquet file?

**Guide ID:** 02.14

**Status:** Illustrated draft

The shop’s sales report shows just one number. A colleague offers to send you a file with just the **Sales** column. Is that enough?

![On the left each strip holds a sale. Ava in West spent $20, Ben in East spent $30 and Mia in West spent $40. In the middle the same data appears in separate Customer, Region and Sales stacks. An arrow from “Total sales?” points to the gold Sales stack.](02.14-parquet.png)

[**Apache Parquet**](https://parquet.apache.org/docs/overview/) is an open file format that stores data by column. On the left, Ava, West and $20 share one wooden strip. In the middle, her $20 sits with the other amounts. It’s still first in its stack, just as Ava is first in **Customer** and West is first in **Region**.

Grouping values this way can save space. In a long stack of regions, a Parquet writer can give West a [short code](https://parquet.apache.org/docs/file-format/data-pages/encodings/) and use it each time West appears.

A Parquet file can hold many [groups of rows](https://parquet.apache.org/docs/concepts/). Picture another set of stacks for each group. The [metadata](https://parquet.apache.org/docs/file-format/) near the end of the file tells a reader where each stack starts and gives the name and data type of each column.

For total sales, the gold stack is enough. **$20 + $30 + $40 = $90.** A database engine such as [DuckDB](https://duckdb.org/docs/2.0/data/parquet/overview#partial-reading) can go straight to the sales amounts and skip the names and regions. Parquet describes how the file is laid out. The engine does the adding.

## What if the report is filtered to West?

Read down **Region**. West comes first and third. Take the first and third amounts from **Sales** and you get **$20 + $40 = $60**.

Now swap Ben’s and Mia’s regions. The gold stack stays exactly the same. West now gets the first two sales, so its total falls to **$50**.

You can leave **Customer** out of the export. Keep **Region** if you want that filter to work. **A column can change the answer without ever appearing on the report.**

If the shop keeps its sales in several Parquet files, which ones belong to the current table? A [table format such as Delta Lake](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#overview) can track that.

[Topic overview](../README.md) · [Supporting research](research.md)
