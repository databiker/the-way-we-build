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

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
