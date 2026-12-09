# What is Delta Lake?

**Guide ID:** 02.15

**Status:** Illustrated draft

The shop’s sales total is $90. At closing time, one till sends in a $10 sale, then another sends in a $25 sale. If you check the total between deliveries, will you see $100?

![Three Parquet files hold sales worth $90 in A, $10 in B and $25 in C. In the transaction log a brace joins “Add B” and “Add C” in one commit. The sales report goes from A alone at $90 straight to A, B and C at $125.](02.15-delta-lake.png)

[**Delta Lake**](https://learn.microsoft.com/en-us/fabric/fundamentals/delta-lake-overview#what-is-delta-lake) is an open table format. The [Parquet files](../09-what-is-a-parquet-file/) hold the rows. A **transaction log** records changes to the table, including which files to add or remove. A [Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables#what-are-delta-lake-tables) uses Delta Lake by default.

Look at the blue slip. File A holds the first three sales, worth $90 in all. The shop wants both tills’ closing sales to appear together, so its closing program groups the two additions into one **transaction**.

The program [writes the files first](https://docs.delta.io/concurrency-control/#optimistic-concurrency-control). If you have access to the files, you could open B and read the $10 while the program is still writing C. Ask the table for the total then and you’ll get **$90**.

Follow the brace on the left page. In one step called a [**commit**](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#overview), the program records both additions in the log. A query uses the log to choose the files for one committed version of the table. For the new version, it adds the sales in A, B and C and gets **$90 + $10 + $25 = $125**.

## What if you really did see $100?

Keep the same files and the same delivery order. This time each till commits its own sale. After the first commit, A and B belong to the table. A query now gives **$100**. Even if the second till commits while that [query is running](https://docs.delta.io/concurrency-control/), you still get $100 because the query keeps the version it started with.

The $100 is **a complete total for that version of the table**. It’s still $25 short of the day’s sales. If the tills publish separately, check that both have committed before you run the closing report.

[Topic overview](../README.md) · [Supporting research](research.md)
