# Research · What is a data pipeline?

[Guide 06.06](README.md)

## Research · Coordinate ingestion

Verified 2026-12-05. Documentation establishes supported interfaces; the two-activity pipeline, limits and recovery drill are this book's proposed exercise. No Fabric tenant run was performed for this draft.

- **06.06 — Notebook activities and identity.** Microsoft, [Notebook activity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity), “Prerequisites”, “Create a notebook activity”, “Configure notebook settings” and Workspace Identity subsection: capacity-backed workspace, selected notebook, connection/authentication settings, exact parameter names and optional Workspace Identity with tenant/workspace prerequisites. Candidate asks the organizer to verify the selected connection and actual run identity; interactive access is not substituted for pipeline evidence.
- **06.06/06.08 — Run evidence and rerun choices.** Microsoft, [Monitor pipeline runs in the legacy Monitoring hub](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs), “View activity input, output, and performance” and “Rerun a pipeline”: inspect activity evidence and choose whole/failed/selected activity reruns. Candidate deliberately starts a new saved pipeline run after changing the flag, avoiding an unverified claim about historical rerun parameter snapshots. A failed activity does not prove the absence of committed writes; the injected failure is explicitly after the callback returns, and the drill requires independent reads.
- **06.07–06.08 — Acceptance and limits.** [Shared utility and local check](../../05-reusable-engineering/practice/02-make-the-implementation-reusable) exercise two inputs, config/data rejection, independently expected record multiplicity, a post-write exception, recovery and repeats. Local SQLite transaction behavior does not establish Delta behavior. Separate Spark schema inspection is needed because row comparison is not a storage-type test. Multi-table transactions, source corrections, empty-batch policy, distributed scale, denied-access exercise and operational release readiness are not demonstrated here.

**Mechanism boundary:** Pipeline orchestration does not make two table writes atomic or decide whether retry is safe. The dedicated replacement targets make this drill bounded. Preserve the duplicate and blank-key records for Chapter 7 rather than silently imposing a business contract in ingestion.

**Open live verification:** Import notebook; upload resources; confirm runtime/default lakehouse/schema and selected pipeline identity; run both activities, bad inputs, intentional post-write failure, new repaired run, repeat, schema/row checks and cleanup. Expected observations in the manuscript are not tenant results.
