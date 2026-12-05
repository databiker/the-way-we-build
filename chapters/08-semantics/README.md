# Chapter 8 · Semantics

**Status:** Draft outline

## Overview

The reader has a data product and needs to expose consistent churn metrics. Build and test a semantic model, then trace a deployed model back to the actual sources and business rules it relies on.

**Learner's question:** How should the team calculate churn consistently?

**By the end:** Build and validate a churn semantic model and trace its upstream sources.

## Sections

### [Give data business meaning](01-give-data-business-meaning/manuscript.md)

**Purpose:** Distinguish semantics and semantic models, then connect facts and dimensions.

**Outcome:** Explain the role of a semantic model and identify facts, dimensions and relationships for the churn example.

**Scope and handoff:** Keep the focus on business meaning before introducing calculations and storage modes.

### [Calculate and serve the result](02-calculate-and-serve-the-result/manuscript.md)

**Purpose:** Use DAX and understand the role of Direct Lake.

**Outcome:** Explain how a DAX measure represents the churn definition and how Direct Lake serves the model.

**Scope and handoff:** Leave the complete model work order and dependency verification to the next section.

### [Build and trace the model](03-build-and-trace-the-model/manuscript.md)

**Purpose:** Complete the semantic model work order and follow actual upstream dependencies.

**Outcome:** Build and validate the churn semantic model, then trace its actual source dependencies.

**Scope and handoff:** Keep natural-language access and agent evaluation for Chapter 9.

## Next chapter

**Bridge to [Chapter 9](../09-ai-ready-data-and-agents/README.md).** Can I trust the answer to a churn question?

[Book index](../../README.md#read-the-book)
