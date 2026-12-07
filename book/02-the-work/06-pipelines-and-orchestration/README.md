# Pipelines and orchestration

Coordinate the reusable ingestion path, verify safe reruns and recover an interrupted delivery.

## Guides

1. [What is a data pipeline?](01-what-is-a-data-pipeline/)
2. [What is a pipeline activity?](02-what-is-a-pipeline-activity/)
3. [How do pipeline dependencies work?](03-how-do-pipeline-dependencies-work/)
4. [What starts a pipeline?](04-what-starts-a-pipeline/)
5. [When can activities run in parallel?](05-when-can-activities-run-in-parallel/)
6. [What makes a rerun safe?](06-what-makes-a-rerun-safe/)
7. [How do we monitor a pipeline run?](07-how-do-we-monitor-a-pipeline-run/)
8. [Work order 02: Ingest a table](08-work-order-02-ingest-a-table/)
9. [When the delivery stops halfway](09-when-the-delivery-stops-halfway/)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **06.06, 06.07, 06.08:** Understand orchestration: activities, sequencing, dependencies, scheduling, triggers, parallel execution, retries, failure handling and monitoring; apply the concepts in an optional ingestion work order. Run the ingestion pipeline, reconcile output with known input records, repeat a batch without unintended duplication, and recover an injected failure. Choose the write and rerun behavior before executing. Carry the same customer records into layer design; production-scale tuning remains outside this small exercise.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
