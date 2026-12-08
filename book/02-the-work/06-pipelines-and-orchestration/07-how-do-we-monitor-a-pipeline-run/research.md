# Research · How do we monitor a pipeline run?

[Guide 06.30](README.md)

## Evidence

Verified 2026-12-07 for Microsoft Fabric Data Factory. Documentation revision: [MicrosoftDocs/fabric-docs `527e037`](https://github.com/MicrosoftDocs/fabric-docs/tree/527e037de260ca98d321fb8574013c4496fda5f6/docs/data-factory).

- **06.30 — Find the execution, then its activities.** Microsoft Learn, [Monitor pipeline runs in the legacy Monitoring hub](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs), sections “Open pipeline run history from a workspace”, “Open the pipeline run detail view” and “View activity input, output, and performance”. Workspace pipeline menu → View run history → Go to monitor; run details expose run ID, status, errors and activity runs. Activity input/output links provide execution evidence. This describes the explicitly named legacy interface.
- **06.30 — Copy metrics describe the transfer.** Microsoft Learn, [Monitor Copy activity](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-copy-activity), “Monitor visually” and property table under “Monitor Copy activity programmatically”. Inspect input, output and errors; `rowsRead` and `rowsCopied` count source and destination rows for applicable scenarios. Fields vary; these row metrics do not apply to files copied as-is without parsing. Equal counts do not establish that the source was the intended month or that the records are correct.
- **06.30 — Interface variation.** Microsoft Learn, [Choose how to monitor pipeline runs](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs), monitoring-options table, and [new Monitoring hub (preview)](https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs-new-monitoring-hub), “View pipeline run history”. The documented preview uses pipeline details → Run history → run ID. The guide labels its legacy capture explicitly.

## Worked example and limits

Our synthetic diagnosis reuses the existing [January](../../05-reusable-engineering/practice/02-make-the-implementation-reusable/january.csv) and [February](../../05-reusable-engineering/practice/02-make-the-implementation-reusable/february.csv) fixtures: three January rows and four February rows. A proposed parsed CSV Copy data activity named **Load February** mistakenly reads `january.csv` and replaces its exclusively owned training target, `ch06_february`. A successful copy can report three rows read and three copied while delivering the wrong month. Independently inspecting the target would show three `2026-01` rows, rather than the expected four `2026-02` rows. An activity name does not enforce its source selection.

This is an explanatory scenario, not an observed Fabric run or the existing ingestion notebook's behavior. That notebook validates inputs; this example deliberately illustrates a copy without an independent month check. February contains a deliberate duplicate and a missing key. Receiving its four raw rows establishes delivery parity only, not business readiness. Count, period and exact-record checks answer different questions; the job's finish time does not establish content freshness. These verification recommendations are our engineering interpretation, not a claim that Fabric performs them automatically.

The official capture establishes where activity status, Input and Output appear. It shows Microsoft's separate demonstration, not the synthetic customer run. No tenant execution was available for this work order; no runnable exercise is claimed. This research develops the outlined monitoring scope without changing adjacent guides.
