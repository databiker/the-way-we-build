# Spark and SQL

**Guide ID:** 06.02

**Status:** Draft manuscript

**Spark** is a processing engine that can distribute work across machines. **SQL** is a language. Spark itself can execute SQL, so these are not opposing choices between “big data” and “queries.” [Apache Spark: SQL and DataFrames](https://spark.apache.org/docs/4.0.0/sql-programming-guide.html)

In the supplied notebook, Python reads our handful of CSV rows on the driver, the process coordinating the job. Spark receives those rows as a **DataFrame**, a table-shaped collection, then writes a Delta table. We deliberately keep these inputs tiny. Loading a large delivery into a Python list would need a different ingestion design; this example does not demonstrate distributed source reading or performance.

After the reusable engineering topic’s January run, inspect the table in the notebook with:

```python
spark.sql("SELECT customer_id, region, region_clean, seats_int FROM dbo.ch06_january").show()
```

`SELECT` chooses columns; `FROM` names the table. `spark.sql` asks Spark to execute the SQL text, and `.show()` displays rows. You should see C101's original ` west ` beside `WEST`, with integer seats 10. Order is unspecified unless we explicitly request one.

Now open the same lakehouse's SQL analytics endpoint and run this read-only query:

```sql
SELECT customer_id, region, region_clean, seats_int
FROM dbo.ch06_january
ORDER BY customer_id;
```

You should see C101, C102 and C103, with seats 10, 8 and 5. Endpoint metadata visibility can lag table creation; if the table is missing, confirm the endpoint and ask the organizer to check synchronization. Do not recreate the table elsewhere to obtain a result. The lakehouse endpoint can query its Delta table data, but cannot insert, update or delete those rows. That is why this exercise writes through Spark and uses the endpoint to inspect. [Microsoft: lakehouse SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)

Explain your choice to a teammate: the notebook supplies a reusable Python procedure and Spark table write; the endpoint supplies a read-only SQL inspection surface. Spark SQL could also express transformations. We chose this arrangement for the exercise's constraints, not because Python must always transform and SQL must always read.

The notebook makes the work inspectable. Next we will separate the instruction that stays the same from the settings that change with each delivery.

[Topic overview](README.md) · [Supporting research](research/06.01-read-and-transform-data.md)
