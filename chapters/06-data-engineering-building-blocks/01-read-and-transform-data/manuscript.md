# Read and transform data

**Status:** Draft manuscript

The doorway to the customer data works. Now two small deliveries arrive beside it: January's customer history and February's. Our worker can reach the crates. What should they do with the contents?

### 06.01 · What is a notebook?

![Illustrated Fabric notebook guide: a Markdown cell explains the work, a code cell cleans the customer region, and the output displays WEST; the compute engine runs the code.](06.01-fabric-notebook.png)

The worker opens an instruction book. One page explains the job; the next contains a step they can run. Underneath, a small grid shows what happened. In Fabric, that book is a **notebook**: text cells explain the work, code cells execute it, and outputs let us inspect the result. The text does not execute, and an old output is not proof that today's input has been processed. [Microsoft: notebook cells and execution](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook)

We will use a supplied notebook rather than ask you to write a program from a blank page. Open [customer_delivery.ipynb](../02-make-the-implementation-reusable/practice/customer_delivery.ipynb) as text in VS Code, or import it into the Fabric workspace prepared below. Its first code cell names the delivery. Later cells load a shared procedure, write a practice table and check the records. The notebook is the instruction book; the running environment supplies the tools that carry out its code.

This chapter introduces a **synthetic history**, extending the fictional customer list from Chapter 2. These are invented records, not an export from that earlier lakehouse. Open [january.csv](../02-make-the-implementation-reusable/practice/january.csv) and [february.csv](../02-make-the-implementation-reusable/practice/february.csv). A CSV is a text file with a header and comma-separated fields. Here one source row is a delivered customer observation for the named month. It is not yet a guaranteed unique customer-month row.

| Delivery | Records to inspect | What to predict |
| --- | --- | --- |
| January | e1: C101, active, 10 seats; e2: C102, active, 8; e3: C103, active, 5 | Three rows; typed seats total 23. |
| February | e4: C101, active, 12; e5: C102, inactive, 0, delivered twice; e6: blank customer ID, active, 4 | Four rows, including both copies of e5 and the blank key; typed seats total 16. |

`event_id` identifies a source event; the repeated e5 is deliberately present. `customer_id` refers to the same fictional customers we met earlier. `status` and `seats` are source observations, not an agreed definition of churn. An absent C103 in February does not establish why that customer is missing. Keep that question for the later product design.

The first small transformation makes a comparison-friendly region value while retaining the original. The supplied notebook includes these two starter cells after its module-loading cell. Read them before executing them:

```python
january_region = " west "
january_clean = january_region.strip().upper()
print(january_clean)
```

```python
february_region = "east"
february_clean = february_region.strip().upper()
print(february_clean)
```

A quoted value is text. The `=` stores a value under a name. `.strip()` removes surrounding spaces and `.upper()` changes letters to uppercase; `print` displays the result. Predict `WEST` and `EAST`. Ask your coding agent to change only the first expression to `.strip().lower()`. Predict `west`, inspect the change, run the cell, then restore `.upper()`. This is a small lesson in reading code and checking one change, not a request to redesign ingestion. These Python string operations are described in the [Python library reference](https://docs.python.org/3/library/stdtypes.html#string-methods).

Before proceeding, choose your practice route. The local route needs Python 3.11 or later, the repository files and permission to run a local script. From the repository root, run:

```sh
python3 chapters/06-data-engineering-building-blocks/02-make-the-implementation-reusable/practice/check_local.py
```

The script creates and removes a temporary SQLite database. SQLite is a small local database used here to rehearse writes and recovery. Its final line should begin `PASS: two inputs`. Lines labeled `EXPECTED_REJECTION` and `EXPECTED_FAILURE` are deliberate checks. This route exercises the shared Python procedure with a local storage adapter. It does not run Spark, a Fabric pipeline or Fabric identity checks.

For the small starter-cell exercises on the local route, open an interactive Python prompt from the repository root:

```sh
python3 -i chapters/06-data-engineering-building-blocks/02-make-the-implementation-reusable/practice/ingestion.py
```

At the `>>>` prompt, enter the two starter blocks above one at a time and compare their printed results. Enter `import ingestion` before lesson 06.03's module-based assertions. After editing the module, enter `exit()`, restart the same command and import it again to load the revised file. The local prompt supplies the executable home for these small examples; the notebook supplies it on the Fabric route.

For the Fabric route, have the training organizer provision a disposable, schema-enabled lakehouse in a capacity-backed workspace. Confirm permission to create/import and run a notebook, upload notebook resources, create/write/read the two training tables, read them through the SQL analytics endpoint, and create/run/monitor a pipeline. Record the workspace and lakehouse IDs and the actual run identity. Never select a shared production lakehouse. The permitted targets are `dbo.ch06_january` and `dbo.ch06_february`; use a fresh lakehouse where both names are absent.

Import the notebook. Attach that lakehouse as its default. In the notebook's **Resources**, upload all `.py`, `.csv` and `.json` files from the linked [practice folder](../02-make-the-implementation-reusable/practice/) directly into **builtin**, without a surrounding `practice` folder. The notebook loads the shared module from there. Use a standard Spark session, with pipeline high concurrency disabled for this exercise; the documented relative resource path has limitations in high concurrency sessions. [Microsoft: built-in notebook resources](https://learn.microsoft.com/en-us/fabric/data-engineering/how-to-use-notebook#notebook-resources)

Have the organizer select an approved supported Fabric runtime and record its version. Microsoft's runtime documentation currently identifies Runtime 2.0 as GA; this draft has not been executed in that runtime or a tenant. The notebook prints Python and Spark versions for the actual run. If setup, resource loading, schema resolution or access fails, stop and report the exact error rather than changing permissions or target paths. You may continue reading the worked example, labeling it as such. [Microsoft: Fabric runtimes](https://learn.microsoft.com/en-us/fabric/data-engineering/runtime-2-0)

### 06.02 · Spark and SQL

Our worker has two ways to inspect the ledger: give the processing equipment a program, or ask it a table-shaped question. **Spark** is a processing engine that can distribute work across machines. **SQL** is a language. Spark itself can execute SQL, so these are not opposing choices between “big data” and “queries.” [Apache Spark: SQL and DataFrames](https://spark.apache.org/docs/4.0.0/sql-programming-guide.html)

In the supplied notebook, Python reads our handful of CSV rows on the driver, the process coordinating the job. Spark receives those rows as a **DataFrame**, a table-shaped collection, then writes a Delta table. We deliberately keep these inputs tiny. Loading a large delivery into a Python list would need a different ingestion design; this example does not demonstrate distributed source reading or performance.

After the next section's January run, inspect the table in the notebook with:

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

[Chapter overview](../README.md) · [Next section](../02-make-the-implementation-reusable/manuscript.md)
