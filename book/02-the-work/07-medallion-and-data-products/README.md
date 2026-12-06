# Medallion architecture and data products

Give Bronze, Silver and Gold distinct responsibilities, conform shared data and define the grain and product contract.

## Guides

- [07.01 · Medallion architecture](07.01-medallion-architecture.md)
- [07.02 · Bronze: preserve the source](07.02-bronze-preserve-the-source.md)
- [07.06 · Where does source data come from?](07.06-where-does-source-data-come-from.md)
- [07.07 · What is a full load or an incremental load?](07.07-what-is-a-full-load-or-an-incremental-load.md)
- [07.08 · What is change data capture?](07.08-what-is-change-data-capture.md)
- [07.09 · When do we append, overwrite or merge?](07.09-when-do-we-append-overwrite-or-merge.md)
- [07.10 · What is schema drift?](07.10-what-is-schema-drift.md)
- [07.11 · How do we preserve source provenance?](07.11-how-do-we-preserve-source-provenance.md)
- [07.12 · How do we handle late and replayed records?](07.12-how-do-we-handle-late-and-replayed-records.md)
- [07.03 · Silver: conform for reuse](07.03-silver-conform-for-reuse.md)
- [07.13 · What is data cleaning?](07.13-what-is-data-cleaning.md)
- [07.14 · How do we deduplicate records?](07.14-how-do-we-deduplicate-records.md)
- [07.15 · What is a conformed entity?](07.15-what-is-a-conformed-entity.md)
- [07.16 · How do we resolve identities across sources?](07.16-how-do-we-resolve-identities-across-sources.md)
- [07.17 · How do we preserve history?](07.17-how-do-we-preserve-history.md)
- [07.18 · How do we reconcile a transformed table?](07.18-how-do-we-reconcile-a-transformed-table.md)
- [07.04 · Gold: build a data product](07.04-gold-build-a-data-product.md)
- [07.19 · How do we choose a product grain?](07.19-how-do-we-choose-a-product-grain.md)
- [07.20 · What is a snapshot versus an event?](07.20-what-is-a-snapshot-versus-an-event.md)
- [07.21 · When should we use a table or a view?](07.21-when-should-we-use-a-table-or-a-view.md)
- [07.22 · Where should business logic live?](07.22-where-should-business-logic-live.md)
- [07.05 · Data contracts and grain](07.05-data-contracts-and-grain.md)
- [07.23 · What makes a data quality check useful?](07.23-what-makes-a-data-quality-check-useful.md)
- [07.24 · What happens when a data contract changes?](07.24-what-happens-when-a-data-contract-changes.md)
- [07.25 · How do we operate a data product?](07.25-how-do-we-operate-a-data-product.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **07.01, 07.02:** Introduce medallion architecture as a separation of responsibilities. Give Bronze its own sequence of guides: source systems, shortcuts versus copies, ingestion, full and incremental loads, CDC, append versus overwrite, schema drift, provenance, freshness, replay and recovery. Assign layer responsibilities and trace source provenance. Give Bronze, Silver and Gold one clear purpose each before examining Bronze. Develop Silver conformance, Gold shaping and customer-month row design in their own guides.
- **07.03, 07.04:** Develop Silver and Gold as distinct concept collections. Silver: cleaning, standardization, deduplication, keys, grain, conformed entities, identity resolution, historical changes, reconciliation and reuse. Gold: data products, consumer requirements, fact and dimension tables, star schemas, grain, snapshots, aggregation, business logic, and tables versus views. Implement and reconcile Silver conformance and a Gold customer-month product, testing duplicates, missing keys and a late or corrected record. Agree on the proposed grain, keys and period boundaries before building; publish their consumer contract in 07.05. Keep the analytical churn measure for the semantic models topic.
- **07.05:** Explain data quality and contracts: completeness, uniqueness, consistency, freshness, schema, ownership and tests. Introduce operating concerns: lineage, observability, idempotency, recovery, performance and cost. Publish and test the product contract, including grain, keys, freshness, correction behavior, ownership and a deliberate contract failure. Retain the tested product as the semantic model's input. Share the business row definitions here; implement and test the analytical calculation in the semantic models topic.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
