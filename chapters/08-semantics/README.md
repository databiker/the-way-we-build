# Chapter 8 · Semantics

**Status:** Draft outline

## Overview

The reader has a data product and needs to expose consistent churn metrics. Build and test a semantic model, then trace a deployed model back to the actual sources and business rules it relies on.

**Learner's question:** How should the team calculate churn consistently?

**By the end:** Build the churn semantic model over the contracted product, justify relationships and storage mode, verify known and edge-case answers and security, and trace actual upstream sources.

## Sections

### [Give data business meaning](01-give-data-business-meaning/manuscript.md)

**Purpose:** Start with semantics: entities, attributes, relationships, terminology, business definitions, metrics, time and ambiguity. Then explain the semantic model, model tables, facts and dimensions, relationships, cardinality, filter propagation, hierarchies and metadata.

**Outcome:** Explain the role of a semantic model and identify facts, dimensions and relationships for the churn example.

**Scope and handoff:** Keep the focus on business meaning before introducing calculations and storage modes.

### [Calculate and serve the result](02-calculate-and-serve-the-result/manuscript.md)

**Purpose:** Build understanding of DAX: measures versus calculated columns, aggregations, row context, filter context, CALCULATE, ratios, totals, time intelligence and measure composition. Compare Import, DirectQuery, Direct Lake and composite storage modes.

**Outcome:** Implement the agreed churn measure, test totals and filtered edge cases against independent expectations, and justify a supported storage mode.

**Scope and handoff:** Leave the complete model work order and dependency verification to the next section.

### [Build and trace the model](03-build-and-trace-the-model/manuscript.md)

**Purpose:** Explain model engineering: definitions and partitions, TMDL, PBIP, XMLA, row/object-level security, identity, query execution, memory and refresh, source control, deployment, parity, regression testing and lineage. Apply these in the model work order.

**Outcome:** Build and query the model; demonstrate parity, filter behavior and allowed/denied access, then trace a result to source evidence.

**Scope and handoff:** Keep natural-language access and agent evaluation for Chapter 9.

## Next chapter

**Bridge to [Chapter 9](../09-ai-ready-data-and-agents/README.md).** Can I trust the answer to a churn question?

[Book index](../../README.md#read-the-book)
