# Coordinate ingestion

**Status:** Draft manuscript

Both deliveries can run through the same instruction book. Our worker now needs someone to call January, wait for it, and then call February—and tell us precisely where work stopped.

### 06.06 · What is a data pipeline?

Picture a dispatcher with a short delivery list. The dispatcher assigns work and watches for completion; the crew still unloads the crate. A **pipeline** coordinates activities, their inputs and their dependencies. Here each activity runs the same notebook. The notebook and shared code do the ingestion; the pipeline decides when to call them. Fabric supplies a Notebook activity for this purpose. [Microsoft: Notebook activity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity)

Continue only after both interactive notebook runs and their record checks pass. You need the permissions and disposable lakehouse recorded in lesson 06.01. In the same workspace, create a Data Factory pipeline named `Ch06CustomerDelivery`. Add two **Notebook** activities and name them `ReceiveJanuary` and `ReceiveFebruary`. Select the imported customer-delivery notebook for both. Connect January's **On success** dependency to February. If January fails, February must not start.

Use this exact activity contract. In **Settings → Base parameters**, enter the names and types that match the marked notebook parameter cell. Confirm the values rather than relying on discovery or defaults:

| Activity | `config_name` (String) | `fail_after_write` (Boolean) | `run_label` (String) |
| --- | --- | --- | --- |
| `ReceiveJanuary` | `january` | false | `pipeline-january` |
| `ReceiveFebruary` | `february` | false | `pipeline-february` |

Select the approved notebook connection/authentication method in each activity. Have the organizer verify that this actual activity identity can execute the notebook and write/read the designated lakehouse. An interactive success under your account is insufficient evidence for the pipeline identity. Keep credentials in the connection, outside JSON. Workspace Identity is one documented activity option with prerequisites; use it only when enabled and approved for this environment. [Microsoft: notebook activity settings and identity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity#configure-notebook-settings)

Set automatic retries to zero and an activity timeout of 20 minutes for this supervised exercise. Allow only one pipeline run at a time. Keep high concurrency disabled to match the supplied resource-loading path. Save, validate the pipeline in the editor, then run it. If parameter names, resource paths or authentication fail, stop and record the setup error. Do not treat a failed setup as the intentional failure in lesson 06.08.

Open run history from the pipeline's menu, or use the **legacy Monitoring hub** described in the linked guide. A tenant using the new preview hub may show different labels; start from the workspace pipeline's run history if needed. Locate this run, then its activity details. Inspect status, inputs, outputs and error information; open the associated notebook execution to see the printed configuration and verification result. The monitoring interface offers rerun controls, but a rerun button does not decide which writes are safe to repeat. [Microsoft: pipeline run details and reruns](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs)

Record Fabric's pipeline run ID, each activity/notebook run identifier or link, start/end times, selected identity/connection, configuration name and the printed batch/target. If an identity cannot be independently confirmed, mark that evidence unresolved rather than inferring it from a name. The label `pipeline-february` is just a convenience; it is not a unique execution identifier.

You should find two successful activities and notebook verification against three January rows and four February rows. If you have only the local route, the local script's ordered function calls illustrate coordination and failure. They are not an observed Fabric pipeline run. Keep the missing Fabric evidence explicit.

### 06.07 · Work order 02: Ingest a table

The work order on the dispatcher's desk reads: “Receive these two fixed customer deliveries into their dedicated practice tables, preserve their records, and make the outcome checkable after a rerun or interruption.”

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

### 06.08 · When the delivery stops halfway

The January crate has arrived. February's dispatcher light turns red. Did its crew write nothing, some rows, or the entire delivery before the light changed?

Use only the disposable training targets. For a clean failure experiment, stop all runs and remove the two practice tables using the cleanup statements below, then confirm they are absent. Keep the inputs, code and expected answers unchanged. Configure `ReceiveFebruary` with Boolean `fail_after_write = true`; January stays false. Save the pipeline and run it once. This is an intentional **post-write failure**, not a mid-transaction corruption test.

The expected sequence is constructed in the supplied code: January writes and verifies; February's write returns; then the module raises `CH06_INJECTED_AFTER_WRITE` before its verification. Expect January to succeed and February to fail. Open February's notebook execution and find the error plus its `write_returned` record. A printout alone is not proof of the stored result. Return to the editable notebook and follow lesson 06.07's fresh-session read procedure: run the parameter-default cell, load the module, define the adapters, then reconcile both tables without executing ingestion. The expected committed state is already three January rows and four February rows, even though the pipeline failed.

If the failure occurred before the injected marker—for example, missing resources or access denied—record the actual stopping point and stop the experiment. Do not repair it by broadening permissions, changing the oracle or pointing to another table. Allow at most two supervised repair attempts or 40 minutes of activity execution; then hand the unresolved setup problem to the organizer.

Now repair the deliberate cause: change February's flag back to Boolean false and save. Start a **new full pipeline run** so the saved configuration is used; retain the original failed run ID. Both writes are safe to repeat only because these are fixed deliveries into exclusively owned replacement tables, with no other writer. Fabric also offers reruns from a failed/selected activity, but this exercise does not rely on how a historical rerun uses edited parameters. For an unfamiliar write contract, stop before retrying.

After recovery, check the schema and reconcile both tables. Repeat the repaired full run once more and check again. Three and four records must remain. In a proposed trace, the evidence would look like this; replace it with actual run IDs and observations in your work record:

| Attempt | January | February | Stored records after independent checks |
| --- | --- | --- | --- |
| Injected failure | Succeeded | Failed after write | January 3, February 4, exact reference rows. |
| New run with flag false | Succeeded | Succeeded and verified | Same records and schema. |
| Unchanged repeat | Succeeded | Succeeded and verified | Same records; no new duplicate copies. |

The local check rehearses this same post-write interruption with SQLite, including rejection of invalid settings/data and a deliberately corrupted equal-count result. That supplies local utility evidence. Only a tenant run can establish this notebook's resource loading, Delta writes, connection identity and pipeline monitoring behavior in Fabric. Neither a documentation review nor a green local script supplies that evidence.

Leave another worker enough information to continue: repository commit/module version; source filenames and immutable batch IDs; target workspace, lakehouse, schema and table; configuration and write rule; runtime versions; run identities and execution IDs; timestamps; error marker; what was stored before recovery; schema and exact-row comparisons; recovery action; and cleanup decision. For this static exercise, freshness means the supplied January and February delivery versions were received in the recorded run, not that the records describe today's customers.

To reset or clean up, stop active runs, confirm the recorded lakehouse again, and execute these statements in a **Spark notebook attached to that lakehouse**, not the read-only SQL analytics endpoint:

```python
spark.sql("DROP TABLE IF EXISTS dbo.ch06_january")
spark.sql("DROP TABLE IF EXISTS dbo.ch06_february")
```

Verify the two tables are absent. Delete only the practice pipeline/notebook and its uploaded resources when finished; keep the repository inputs and expected answers. If continuing to Chapter 7, retain the two tables and the work record instead. A clean reset is also possible by creating a new disposable lakehouse and reattaching the notebook after confirming its identity and permissions. Never drop the chapter's source shortcut or another team's table.

We can now receive two deliveries through shared code, explain the rerun rule and recover a visible interruption without changing the promised result. The records still contain a duplicate and a missing key. The next chapter asks what belongs in source-aligned storage, what needs conformance and what a reliable customer-month product should promise.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
