# Work order 02: Ingest a table

**Guide ID:** 06.07

**Status:** Draft manuscript

The work order is: “Receive these two fixed customer deliveries into their dedicated practice tables, preserve their records, and make the outcome checkable after a rerun or interruption.”

Before running again, explain the write contract in your own words. Each table holds the complete contents of one fixed delivery. Replacement removes that table's previous rows and writes this delivery again. Append would add another copy on every retry. Updating selected records would require deciding keys and correction rules we have not established. For these exclusive, disposable targets, we chose replacement. Two table writes do not form one transaction: January may succeed while February fails.

Check the result at three levels. First, confirm the notebook/activity status. Second, inspect the schema in Spark:

```python
spark.table("dbo.ch06_january").printSchema()
spark.table("dbo.ch06_february").printSchema()
```

Compare the names and types with `ingestion.COLUMNS` and the explicit notebook schema: nine columns, with only `seats_int` an integer and the others strings. Third, compare the actual rows to the independent expected CSVs. Open the editable notebook in a standard interactive Spark session attached to the recorded default lakehouse. Run its first code cell (the parameter defaults), its module-loading cell, and the cell labeled **Storage adapter definitions only**, in that order. These cells define the log labels, load the reference files and define `read` without writing a table. Skip the ingestion execution cell and **Run all**. In a new code cell, run:

```python
ingestion.reconcile(read("ch06_january"), root / "ch06_january_expected.csv")
ingestion.reconcile(read("ch06_february"), root / "ch06_february_expected.csv")
print("Both deliveries match the reference records")
```

No exception and that message mean the row comparison passed for this read. Keep its run/time with the schema evidence. The program compares values and column names; the separate schema inspection checks storage types.

Use the SQL analytics endpoint for a second readable inspection:

```sql
SELECT batch_id, COUNT(*) AS rows_received, SUM(seats_int) AS seats_received
FROM dbo.ch06_january
GROUP BY batch_id;

SELECT batch_id, COUNT(*) AS rows_received, SUM(seats_int) AS seats_received
FROM dbo.ch06_february
GROUP BY batch_id;

SELECT event_id, customer_id, seats_int
FROM dbo.ch06_february
ORDER BY event_id;
```

`GROUP BY` collects rows with the same batch value; `SUM` adds the typed seats. Expect January `2026-01 / 3 / 23` and February `2026-02 / 4 / 16`. The final query should show e4/C101/12, two e5/C102/0 rows and e6/empty customer ID/4. Compare the complete records through `reconcile` too; aggregate totals cannot replace that check.

Run the pipeline again with identical inputs and compare the same evidence. There must still be three and four rows, not six and eight. Exactly two e5 records remain because the source contained a duplicate; exactly four would mean the retry created additional copies. Distinguish an existing source duplicate from unintended duplication caused by ingestion.

Acceptance is unchanged from the work order: expected schema and row-level checks pass, reruns behave as specified, failures are visible and the execution is documented. At this point the happy path and repeat are checked. The final lesson tests the part a successful first run cannot establish: recovery.

[Topic overview](README.md) · [Supporting research](research/06.06-coordinate-ingestion.md)
