# How do we monitor a pipeline run?

**Guide ID:** 06.30

**Status:** Illustrated draft

A Microsoft Fabric pipeline can run many times. Monitoring means following **one execution** from its overall status into the activities and evidence that explain what happened.

![Three painted panels follow the selected failed Run 242 at 09:00 into a successful Copy data activity, a failed Notebook activity, and the notebook's illustrative Access denied error.](06.30-monitor-pipeline-run.png)

Start with the highlighted **09:00** attempt. The successful 08:00 run is a different execution. Follow Run 242 into the middle panel: the copy succeeded in 12 seconds, then the notebook failed after 4 seconds. The overall failed status tells you to investigate; the activity detail tells you **which step** needs attention. Durations also show where time was spent.

Follow the failed notebook to its error record. **Access denied** is a reason to investigate that activity's access before choosing a recovery action. Its input settings and any reported output provide more context. The run labels, timings and error wording here are illustrative, rather than a recorded Fabric execution.

**Find this evidence in Fabric.** In the legacy interface, open the pipeline's workspace menu, choose **View run history**, then **Go to monitor**. Match the pipeline and start time, select the run, and keep its **run ID** so another person can inspect the same attempt. Read its activity statuses and durations, then open the relevant activity's Input, Output or failure details. [Run history and activity details](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs) · [Activity evidence and errors](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity)

![Supporting Microsoft Fabric legacy screenshot: MyDemoPipeline run details, with the Copy data1 row showing Succeeded, a 17-second duration, and boxed Input and Output icons. The right pane contains the run ID.](06.30-fabric-run-details.png)

This supporting screenshot is **Microsoft Learn's separate example**, `MyDemoPipeline`. Find the `Copy data1` row: it succeeded in **17 seconds**, and its boxed **Input** and **Output** icons open that activity's evidence. The captured run succeeded, so it does not demonstrate an error. [Screenshot credit: Microsoft Learn](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs#open-the-pipeline-run-detail-view)

For a Copy activity, select its name to inspect transfer details. Microsoft's separate [Copy details capture](06.30-fabric-copy-details.png) reports **69,557 rows read and written**. Available metrics depend on the copy type; row counts are unavailable for files copied as-is without parsing. The [full run-history capture](06.30-fabric-run-history.png) supplies additional navigation context. [Copy monitoring](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity)

The documented **new Monitoring hub (preview)** uses pipeline → **Run history** → run ID. Its last-run view includes status, start/end times, duration and activities, with a refresh control. [Preview monitoring](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs-new-monitoring-hub)

After inspecting the run, verify that the target contains the expected records and period. A successful execution or matching transfer counts do not prove the promised data arrived. Before rerunning a failure, inspect what was already written; the [recovery guide](../09-when-the-delivery-stops-halfway/) explains a failure after a write.

[Topic overview](../README.md) · [Supporting research](research.md)
