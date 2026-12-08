# How do we monitor a pipeline run?

**Guide ID:** 06.30

**Status:** Illustrated draft

A Microsoft Fabric pipeline can run many times. Monitoring means following **one execution** from its overall status into the activities and evidence that explain what happened.

![Three monitoring steps with genuine Fabric interface excerpts: find the execution in run history, inspect its activity status and duration, then open Input, Output or error details.](06.30-monitor-pipeline-run.png)

**1 · Find the run.** In the legacy interface, open the pipeline's workspace menu, choose **View run history**, then **Go to monitor**. Match the pipeline and start time to the attempt you care about, then open its run details. Check its status and keep the **run ID**, which identifies that execution. The first excerpt shows why the pipeline name alone is insufficient: `First_Pipeline` appears twice, with different start times. [Run history and details](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs)

**2 · Inspect its activities.** Read the activity rows to see which steps succeeded, failed or are still running. Check their durations to locate time spent; compare with previous runs before calling something unusually slow. In the second excerpt, `Copy data1` succeeded and took **17 seconds**. If a step fails, open that activity's **error details** to investigate the cause. This captured activity succeeded, so it has no failure to diagnose. [Activity evidence and errors](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity)

**3 · Open the evidence.** The boxed **Input** and **Output** icons belong to that activity row. Input shows the execution's settings; output provides the reported result. Select the Copy activity itself for transfer details. The third excerpt shows **69,557 rows read** and **69,557 rows written**. Those counts describe the transfer. Available metrics depend on the copy type; row counts are unavailable when files are copied as-is without parsing. [Copy monitoring and metrics](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity)

The image uses **Microsoft Learn's separate documentation examples in the legacy interface**, assembled with enlarged excerpts. Open the unchanged captures for context: [run history](06.30-fabric-run-history.png), [run details, including the run-ID pane](06.30-fabric-run-details.png), and [Copy activity details](06.30-fabric-copy-details.png).

In the documented **new Monitoring hub (preview)**, select the pipeline, open **Run history**, then select the relevant run ID. Its last-run view includes status, start/end times, duration and activities, with a refresh control for updated information. [Preview monitoring](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs-new-monitoring-hub)

Finally, check the destination against the promised delivery: expected records, period and freshness. Successful execution and matching transfer counts do not establish all of that. If a run failed, inspect what was written before choosing a rerun; the [recovery guide](../09-when-the-delivery-stops-halfway/) explains a failure after a write.

[Topic overview](../README.md) · [Supporting research](research.md)
