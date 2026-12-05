# Chapter 7 · Medallion architecture and products

**Status:** Draft outline

## Overview

The reader can bring data into the platform. Organize it into source-aligned, shared conformed and consumption-ready layers with clear responsibilities, grain and contracts.

**Learner's question:** How do raw records become a churn data product?

**By the end:** Explain the responsibilities of Bronze, Silver and Gold and specify a data product's grain and contract.

## Sections

### [Give each layer a purpose](01-give-each-layer-a-purpose/manuscript.md)

**Purpose:** Meet the medallion architecture and its source-aligned Bronze layer.

**Outcome:** Classify raw source-aligned data as Bronze and explain why each layer has a distinct responsibility.

**Scope and handoff:** Leave conformed and consumption-ready definitions to the next section.

### [Conform and publish shared data](02-conform-and-publish-shared-data/manuscript.md)

**Purpose:** Follow Silver conformance into reusable Gold data products.

**Outcome:** Trace the customer data through Silver conformance into a reusable Gold product.

**Scope and handoff:** Distinguish layer responsibilities before specifying the product contract.

### [Define the contract](03-define-the-contract/manuscript.md)

**Purpose:** Specify grain and the expectations consumers can rely on.

**Outcome:** State the intended grain and consumer-facing expectations of the churn data product.

**Scope and handoff:** Do not define the analytical calculation in the data contract; the semantic model follows.

## Next chapter

**Bridge to [Chapter 8](../08-semantics/README.md).** How should the team calculate churn consistently?

[Book index](../../README.md#read-the-book)
