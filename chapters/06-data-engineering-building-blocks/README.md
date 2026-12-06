# Chapter 6 · Data engineering building blocks

**Status:** Draft outline

## Overview

The customer data is accessible. Follow two tiny synthetic deliveries through a notebook, shared code and validated settings, then let a pipeline coordinate them. Inspect the records after a deliberate post-write failure and a repaired run. The supplied local rehearsal checks the shared procedure; the Fabric path remains an untested tenant exercise.

**Learner's question:** How do I bring in the next table?

**By the end:** Implement a parameterized ingestion path for two small inputs, verify expected records and safe reruns, then diagnose and recover a failed pipeline activity.

## Sections

### [Read and transform data](01-read-and-transform-data/manuscript.md)

**Purpose:** Understand notebooks and their cells, execution order, state and sessions; distinguish notebooks from compute engines, Spark, distributed execution, partitions and SQL; then use Python/PySpark, DataFrames, selection, filtering, joins, unions, aggregation and table reads/writes.

**Outcome:** Read and change a small supplied notebook or query, explain its inputs and outputs, and choose an engine for the example's constraints.

**Scope and handoff:** Explain building blocks before extracting reusable patterns.

### [Make the implementation reusable](02-make-the-implementation-reusable/manuscript.md)

**Purpose:** Build reusable engineering foundations: functions, utilities, modules, libraries, dependencies, environments, configuration and parameters; separate logic from configuration.

**Outcome:** Extract one tested shared operation and run it with two validated configurations, rejecting a malformed setting.

**Scope and handoff:** Do not introduce orchestration until the individual building blocks are clear.

### [Coordinate ingestion](03-coordinate-ingestion/manuscript.md)

**Purpose:** Understand orchestration: activities, sequencing, dependencies, scheduling, triggers, parallel execution, retries, failure handling and monitoring; apply the concepts in an optional ingestion work order.

**Outcome:** Run the ingestion pipeline, reconcile output with known input records, repeat a batch without unintended duplication, and recover an injected failure.

**Scope and handoff:** Choose the write and rerun behavior before executing. Carry the same customer records into layer design; production-scale tuning remains outside this small exercise.

## Next chapter

**Bridge to [Chapter 7](../07-medallion-architecture-and-products/README.md).** How do raw records become a churn data product?

[Book index](../../README.md#read-the-book)

