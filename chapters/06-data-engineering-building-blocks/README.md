# Chapter 6 · Data engineering building blocks

**Status:** Draft outline

## Overview

The customer data is accessible. Introduce the basic building blocks used to ingest and transform data, then show how a repeatable pattern can serve more than one source.

**Learner's question:** How do I bring in the next table?

**By the end:** Choose appropriate engineering building blocks and ingest a table using a reusable pattern.

## Sections

### [Read and transform data](01-read-and-transform-data/manuscript.md)

**Purpose:** Meet notebooks, Spark and SQL as tools for data engineering.

**Outcome:** Identify when to use a notebook, Spark or SQL to read and transform data in the example.

**Scope and handoff:** Explain building blocks before extracting reusable patterns.

### [Make the implementation reusable](02-make-the-implementation-reusable/manuscript.md)

**Purpose:** Separate utilities, configuration and parameters from repeated logic.

**Outcome:** Distinguish reusable logic from source-specific configuration and parameters in an ingestion pattern.

**Scope and handoff:** Do not introduce orchestration until the individual building blocks are clear.

### [Coordinate ingestion](03-coordinate-ingestion/manuscript.md)

**Purpose:** Use a pipeline and complete an ingestion work order.

**Outcome:** Coordinate the ingestion steps in a pipeline and inspect the result of the ingestion work order.

**Scope and handoff:** Keep the focus on moving and transforming data; layer responsibilities and data contracts follow.

## Next chapter

**Bridge to [Chapter 7](../07-medallion-architecture-and-products/README.md).** How do raw records become a churn data product?

[Book index](../../README.md#read-the-book)
