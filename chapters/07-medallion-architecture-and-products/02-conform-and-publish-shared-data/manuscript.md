# Conform and publish shared data

**Status:** Draft outline

Follow Silver conformance into reusable Gold data products.

### 07.03 · Silver: conform for reuse

The sorting room standardizes labels and resolves duplicate customer identities before distributing materials to product makers. Turn disparate sources into consistent, reusable information. Silver applies agreed cleaning, standardization and conformance so downstream products can share trusted entities and attributes.

Work order 03: conform sample customer records. Validate key uniqueness, expected mappings, null handling and reconciliation with source data.

Shared business foundations should not be reimplemented for every report.

### 07.04 · Gold: build a data product

A finished product leaves the workshop with a defined purpose, specifications and known quality checks. Prepare data for a defined consumer and purpose. Gold exposes consumption-ready tables or views at an intentional grain, with business logic placed according to architectural boundaries.

Before choosing a Gold destination, ask what one row means. Use a tiny expected customer-month table to make grain visible. Agree on customer identity, month boundaries and how a late or corrected record should affect that row.

Work order 04: build the small customer-month Gold product over the shared Silver data. Agree on grain, inputs, row meaning, period boundaries, freshness and expected records before implementation. Make the contract concrete in the next section; keep the analytical churn measure for Chapter 8.

A Gold product is designed for consumption, not just another transformed table.

Use the same fixture to reconcile source, Silver and Gold counts and explain any intentional difference. Introduce a duplicate identity, missing key and corrected record; require the implemented conformance and product logic to produce the agreed result. Contrast shared customer standardization with consumer-specific shaping so a second model can reuse Silver without inheriting an accidental churn-only rule.

[Chapter overview](../README.md) · [Next section](../03-define-the-contract/manuscript.md)
