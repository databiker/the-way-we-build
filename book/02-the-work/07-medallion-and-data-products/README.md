# Medallion architecture and data products

Give Bronze, Silver and Gold distinct responsibilities, conform shared data and define the grain and product contract.

## Guides

- [07.01 · Medallion architecture](07.01-medallion-architecture.md)
- [07.02 · Bronze: preserve the source](07.02-bronze-preserve-the-source.md)
- [07.03 · Silver: conform for reuse](07.03-silver-conform-for-reuse.md)
- [07.04 · Gold: build a data product](07.04-gold-build-a-data-product.md)
- [07.05 · Data contracts and grain](07.05-data-contracts-and-grain.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **07.01, 07.02:** Introduce medallion architecture as a separation of responsibilities. Give Bronze its own sequence of guides: source systems, shortcuts versus copies, ingestion, full and incremental loads, CDC, append versus overwrite, schema drift, provenance, freshness, replay and recovery. Assign layer responsibilities and trace source provenance. Give Bronze, Silver and Gold one clear purpose each before examining Bronze. Leave Silver conformance, Gold shaping and customer-month row design to the next guide.
- **07.03, 07.04:** Develop Silver and Gold as distinct concept collections. Silver: cleaning, standardization, deduplication, keys, grain, conformed entities, identity resolution, historical changes, reconciliation and reuse. Gold: data products, consumer requirements, fact and dimension tables, star schemas, grain, snapshots, aggregation, business logic, and tables versus views. Implement and reconcile Silver conformance and a Gold customer-month product, testing duplicates, missing keys and a late or corrected record. Agree on the proposed grain, keys and period boundaries before building; publish their consumer contract in the next guide. Keep the analytical churn measure for the semantic models topic.
- **07.05:** Explain data quality and contracts: completeness, uniqueness, consistency, freshness, schema, ownership and tests. Introduce operating concerns: lineage, observability, idempotency, recovery, performance and cost. Publish and test the product contract, including grain, keys, freshness, correction behavior, ownership and a deliberate contract failure. Retain the tested product as the semantic model's input. Share the business row definitions here; implement and test the analytical calculation in the semantic models topic.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
