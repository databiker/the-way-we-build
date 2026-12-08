# How do we monitor a pipeline run?

**Guide ID:** 06.30

**Status:** Illustrated draft

Your Microsoft Fabric pipeline has finished its customer-history delivery. The activity is called **Load February** and its status is **Succeeded**. Can you use the result for February's churn analysis?

![A successful Fabric copy reads january.csv and copies three rows. A separate check of ch06_february expects four February rows but finds three January rows. The wrong file was copied successfully.](06.30-monitor-pipeline-run.png)

Look at the circled **january.csv**. The copy did what it was configured to do: read three rows and copy three rows. Its name, *Load February*, did not make it select February's file. On the right, checking the target table reveals January data where February was required. Investigate the source selection before using that table. This is a synthetic diagnosis using the collection's small customer files, not a recorded Fabric run.

Start with the particular execution you care about. In the **legacy Monitoring hub**, open the pipeline's workspace menu, select **View run history**, then **Go to monitor**. Find the relevant run by its time and open its details. Keep its run ID so another person can inspect the same attempt. Review each activity's status and duration; if one failed, open its error details. Then inspect its **Input** and **Output**. [Fabric run monitoring](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs)

**Find the evidence in Fabric.** This genuine Microsoft documentation screenshot shows a different pipeline, `MyDemoPipeline`, in the legacy interface. Find the `Copy data1` row: where would you open its input, and where would you open its output?

![Microsoft Fabric legacy run details for MyDemoPipeline. The Copy data1 activity row shows Succeeded, a 17-second duration, and separate red-boxed Input and Output icons. The right pane shows the pipeline run ID.](06.30-fabric-run-details.png)

The two boxed icons under **Input** and **Output** open that activity's evidence. For a Copy data activity, check the source and destination settings and the available transfer metrics. Counts such as rows read and rows copied help explain what moved; available fields depend on the copy type. These row counts are unavailable for files copied as-is without parsing. [Screenshot credit: Microsoft Learn](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs#open-the-pipeline-run-detail-view) · [Copy activity monitoring](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity)

Return to the target separately. Compare its records and period with the expected delivery: here, **four rows for `2026-02`**, rather than three for `2026-01`. A recent completion time does not make old contents fresh. Even matching row counts cannot reveal every wrong value or duplicate; compare the actual records too. February's raw example deliberately includes a duplicate and a missing customer key, so receiving all four rows would establish delivery, with data cleaning still ahead.

Fabric also documents a **new Monitoring hub (preview)**: select the pipeline, open **Run history**, then the relevant run ID. The layout differs from the screenshot; the task remains to connect one execution's evidence to the data it delivered. [Preview run history](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs-new-monitoring-hub#view-pipeline-run-history-in-the-new-monitoring-hub)

**Check the run, then verify the data.** If an activity failed, inspect what reached the target before deciding whether to rerun it. The [recovery guide](../09-when-the-delivery-stops-halfway/) follows a failure that happens after a write.

[Topic overview](../README.md) · [Supporting research](research.md)
