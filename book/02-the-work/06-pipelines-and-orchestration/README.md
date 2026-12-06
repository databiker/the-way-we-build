# Pipelines and orchestration

Coordinate the reusable ingestion path, verify safe reruns and recover an interrupted delivery.

## Guides

- [06.06 · What is a data pipeline?](06.06-what-is-a-data-pipeline.md)
- [06.25 · What is a pipeline activity?](06.25-what-is-a-pipeline-activity.md)
- [06.26 · How do pipeline dependencies work?](06.26-how-do-pipeline-dependencies-work.md)
- [06.27 · What starts a pipeline?](06.27-what-starts-a-pipeline.md)
- [06.28 · When can activities run in parallel?](06.28-when-can-activities-run-in-parallel.md)
- [06.29 · What makes a rerun safe?](06.29-what-makes-a-rerun-safe.md)
- [06.30 · How do we monitor a pipeline run?](06.30-how-do-we-monitor-a-pipeline-run.md)
- [06.07 · Work order 02: Ingest a table](06.07-work-order-02-ingest-a-table.md)
- [06.08 · When the delivery stops halfway](06.08-when-the-delivery-stops-halfway.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **06.06, 06.07, 06.08:** Understand orchestration: activities, sequencing, dependencies, scheduling, triggers, parallel execution, retries, failure handling and monitoring; apply the concepts in an optional ingestion work order. Run the ingestion pipeline, reconcile output with known input records, repeat a batch without unintended duplication, and recover an injected failure. Choose the write and rerun behavior before executing. Carry the same customer records into layer design; production-scale tuning remains outside this small exercise.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
