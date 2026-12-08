# Research · How do we monitor a pipeline run?

[Guide 06.30](README.md)

## Evidence

Verified 2026-12-07 for Microsoft Fabric Data Factory. Documentation revision: [MicrosoftDocs/fabric-docs `527e037`](https://github.com/MicrosoftDocs/fabric-docs/tree/527e037de260ca98d321fb8574013c4496fda5f6/docs/data-factory).

- **06.30 — Execution selection and activity inspection.** Microsoft Learn, [Monitor pipeline runs in the legacy Monitoring hub](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs), “Open pipeline run history from a workspace”, “Open the pipeline run detail view” and “View activity input, output, and performance”. Locate the intended execution, open its details, then inspect the activity runs and evidence. Run IDs distinguish executions. The Gantt section supports comparing timing across runs. The capture's historical menu labels and example dates are not evidence of a current tenant layout; the guide names the documented legacy route.
- **06.30 — Errors and Copy evidence.** Microsoft Learn, [Monitor Copy activity](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity), “Monitor visually” and property table under “Monitor Copy activity programmatically”. Activity input, output, errors on failure, status and duration are available for investigation. Selecting the Copy activity opens further transfer details. Metrics vary by scenario; `rowsRead` and `rowsCopied` do not apply to files copied as-is without parsing.
- **06.30 — Preview route and active-run refresh.** Microsoft Learn, [new Monitoring hub (preview)](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs-new-monitoring-hub), “Review the last run” and “View pipeline run history”. Pipeline → Run history → run ID; last-run details include status, start/end times, duration and activities, with refresh. Preview and legacy layouts must not be conflated.

## Answer and limits

Monitoring follows a particular execution into its activities, status/timing and diagnostic evidence. The selected explanatory form is a product walkthrough. A synthetic business scenario is unnecessary. Verifying target records, delivery period and freshness is an additional engineering check; matching transfer counts alone cannot establish those properties. Inspecting prior stored results before rerunning follows the neighboring recovery guide.

The three unchanged official captures show separate examples: First_Pipeline run history; MyDemoPipeline with Copy data1 (17 seconds); and a Copy detail view with 69,557 rows read/written. Do not present them as one recorded execution or reconcile their different durations. Successful captures do not demonstrate a failure diagnosis. The conditional instruction to inspect activity errors is supported by the Copy documentation, not by a visible failure in these images.

No Fabric tenant run was performed. The walkthrough teaches documented navigation and evidence interpretation, not a tested hands-on exercise. Alerts, KQL, capacity tuning and rerun implementation remain outside this guide. Earlier fixture-specific diagnosis is superseded by this direct answer to the assigned monitoring question; adjacent guides are unchanged.
