# Chapter 7 · Medallion architecture and products

**Status:** Draft outline

## Overview

The reader can bring data into the platform. Organize it into source-aligned, shared conformed and consumption-ready layers with clear responsibilities, grain and contracts.

**Learner's question:** How do raw records become a churn data product?

**By the end:** Build shared Silver customer data and a Gold customer-month product; justify the layer boundaries and verify grain, keys, quality, freshness and a corrected record against its contract.

## Sections

### [Give each layer a purpose](01-give-each-layer-a-purpose/manuscript.md)

**Purpose:** Meet the medallion architecture as an overview of layer responsibilities, then examine its source-aligned Bronze layer.

**Outcome:** Assign layer responsibilities and trace source provenance.

**Scope and handoff:** Give Bronze, Silver and Gold one clear purpose each before examining Bronze. Leave Silver conformance, Gold shaping and customer-month row design to the next section.

### [Conform and publish shared data](02-conform-and-publish-shared-data/manuscript.md)

**Purpose:** Follow Silver conformance into reusable Gold data products.

**Outcome:** Implement and reconcile Silver conformance and a Gold customer-month product, testing duplicates, missing keys and a late or corrected record.

**Scope and handoff:** Agree on the proposed grain, keys and period boundaries before building; publish their consumer contract in the next section. Keep the analytical churn measure for Chapter 8.

### [Define the contract](03-define-the-contract/manuscript.md)

**Purpose:** Specify grain and the expectations consumers can rely on.

**Outcome:** Publish and test the product contract, including grain, keys, freshness, correction behavior, ownership and a deliberate contract failure.

**Scope and handoff:** Retain the tested product as the semantic model's input. Share the business row definitions here; implement and test the analytical calculation in Chapter 8.

## Next chapter

**Bridge to [Chapter 8](../08-semantics/README.md).** How should the team calculate churn consistently?

[Book index](../../README.md#read-the-book)
