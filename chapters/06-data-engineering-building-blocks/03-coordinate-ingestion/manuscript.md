# Coordinate ingestion

**Status:** Draft outline

Use a pipeline and complete an ingestion work order.

### 06.06 · What is a data pipeline?

A dispatcher tells the receiving crew when to work, waits for completion and sends the next job to the processing crew. A pipeline coordinates data activities and dependencies. A Fabric Data Factory pipeline can orchestrate tasks such as copying data, running notebooks and conditional activities, with triggers and monitoring as supported.

Inspect a training pipeline run. Identify inputs, dependencies, success and failure paths, and the evidence of completion.

The pipeline coordinates work; individual activities perform it.

### 06.07 · Work order 02: Ingest a table

Receive a new batch of customer records and preserve it in the appropriate storage area. Establish a reproducible path from a source to a target table. Use an existing ingestion pattern where applicable; choose the supported access method, define settings and add only missing logic.

Acceptance: expected schema and row-level checks pass, reruns behave as specified, failures are visible, and the execution is documented.

A one-time successful run is not yet a dependable process.

### 06.08 · When the delivery stops halfway

The dispatcher sees that a crate arrived but the next machine stopped. Supply a small pipeline with an injected activity failure and a known batch identity. Inspect the run evidence, identify what was already written, repair the cause and retry only as the chosen write contract allows. Compare the recovered result with independently expected rows, then rerun the same batch and check for unintended duplicates or missing records.

Keep the example bounded to recoverable training data. Record source, target, configuration, batch and run identifiers, expected freshness, failure signal and cleanup so another reader can repeat the diagnosis. Later chapters assign architectural responsibilities and release ownership; this exercise first establishes that a green orchestration status alone is insufficient.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
