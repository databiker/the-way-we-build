# When the delivery stops halfway

**Guide ID:** 06.08

**Status:** Draft manuscript

The January activity succeeds and the February activity fails. Did February write nothing, some rows, or all its rows before the failure?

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

Verify the two tables are absent. Delete only the practice pipeline/notebook and its uploaded resources when finished; keep the repository inputs and expected answers. If continuing to the medallion architecture topic, retain the two tables and the work record instead. A clean reset is also possible by creating a new disposable lakehouse and reattaching the notebook after confirming its identity and permissions. Never drop the chapter's source shortcut or another team's table.

We can now receive two deliveries through shared code, explain the rerun rule and recover a visible interruption without changing the promised result. The records still contain a duplicate and a missing key. The medallion architecture topic asks what belongs in source-aligned storage, what needs conformance and what a reliable customer-month product should promise.

[Topic overview](README.md) · [Supporting research](research/06.06-coordinate-ingestion.md)
