# Chapter 7 · Medallion architecture and products

**Status:** Draft outline

## Overview

The reader can bring data into the platform. Organize it into source-aligned, shared conformed and consumption-ready layers with clear responsibilities, grain and contracts.

**Learner's question:** How do raw records become a churn data product?

**By the end:** Explain layer boundaries, source preservation, shared conformance and consumption-ready products; the practical path builds Silver and Gold and tests grain, keys, quality, freshness and corrections.

## Sections

### [Give each layer a purpose](01-give-each-layer-a-purpose/manuscript.md)

**Purpose:** Introduce medallion architecture as a separation of responsibilities. Give Bronze its own sequence of guides: source systems, shortcuts versus copies, ingestion, full and incremental loads, CDC, append versus overwrite, schema drift, provenance, freshness, replay and recovery.

**Outcome:** Assign layer responsibilities and trace source provenance.

**Scope and handoff:** Give Bronze, Silver and Gold one clear purpose each before examining Bronze. Leave Silver conformance, Gold shaping and customer-month row design to the next section.

### [Conform and publish shared data](02-conform-and-publish-shared-data/manuscript.md)

**Purpose:** Develop Silver and Gold as distinct concept collections. Silver: cleaning, standardization, deduplication, keys, grain, conformed entities, identity resolution, historical changes, reconciliation and reuse. Gold: data products, consumer requirements, fact and dimension tables, star schemas, grain, snapshots, aggregation, business logic, and tables versus views.

**Outcome:** Implement and reconcile Silver conformance and a Gold customer-month product, testing duplicates, missing keys and a late or corrected record.

**Scope and handoff:** Agree on the proposed grain, keys and period boundaries before building; publish their consumer contract in the next section. Keep the analytical churn measure for Chapter 8.

### [Define the contract](03-define-the-contract/manuscript.md)

**Purpose:** Explain data quality and contracts: completeness, uniqueness, consistency, freshness, schema, ownership and tests. Introduce operating concerns: lineage, observability, idempotency, recovery, performance and cost.

**Outcome:** Publish and test the product contract, including grain, keys, freshness, correction behavior, ownership and a deliberate contract failure.

**Scope and handoff:** Retain the tested product as the semantic model's input. Share the business row definitions here; implement and test the analytical calculation in Chapter 8.

## Next chapter

**Bridge to [Chapter 8](../08-semantics/README.md).** How should the team calculate churn consistently?

[Book index](../../README.md#read-the-book)
