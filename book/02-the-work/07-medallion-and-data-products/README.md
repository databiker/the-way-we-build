# Medallion architecture and data products

Give Bronze, Silver and Gold distinct responsibilities, conform shared data and define the grain and product contract.

## Guides

1. [Medallion architecture](01-medallion-architecture.md)
2. [Bronze: preserve the source](02-bronze-preserve-the-source.md)
3. [Where does source data come from?](03-where-does-source-data-come-from.md)
4. [What is a full load or an incremental load?](04-what-is-a-full-load-or-an-incremental-load.md)
5. [What is change data capture?](05-what-is-change-data-capture.md)
6. [When do we append, overwrite or merge?](06-when-do-we-append-overwrite-or-merge.md)
7. [What is schema drift?](07-what-is-schema-drift.md)
8. [How do we preserve source provenance?](08-how-do-we-preserve-source-provenance.md)
9. [How do we handle late and replayed records?](09-how-do-we-handle-late-and-replayed-records.md)
10. [Silver: conform for reuse](10-silver-conform-for-reuse.md)
11. [What is data cleaning?](11-what-is-data-cleaning.md)
12. [How do we deduplicate records?](12-how-do-we-deduplicate-records.md)
13. [What is a conformed entity?](13-what-is-a-conformed-entity.md)
14. [How do we resolve identities across sources?](14-how-do-we-resolve-identities-across-sources.md)
15. [How do we preserve history?](15-how-do-we-preserve-history.md)
16. [How do we reconcile a transformed table?](16-how-do-we-reconcile-a-transformed-table.md)
17. [Gold: build a data product](17-gold-build-a-data-product.md)
18. [How do we choose a product grain?](18-how-do-we-choose-a-product-grain.md)
19. [What is a snapshot versus an event?](19-what-is-a-snapshot-versus-an-event.md)
20. [When should we use a table or a view?](20-when-should-we-use-a-table-or-a-view.md)
21. [Where should business logic live?](21-where-should-business-logic-live.md)
22. [Data contracts and grain](22-data-contracts-and-grain.md)
23. [What makes a data quality check useful?](23-what-makes-a-data-quality-check-useful.md)
24. [What happens when a data contract changes?](24-what-happens-when-a-data-contract-changes.md)
25. [How do we operate a data product?](25-how-do-we-operate-a-data-product.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **07.01, 07.02:** Introduce medallion architecture as a separation of responsibilities. Give Bronze its own sequence of guides: source systems, shortcuts versus copies, ingestion, full and incremental loads, CDC, append versus overwrite, schema drift, provenance, freshness, replay and recovery. Assign layer responsibilities and trace source provenance. Give Bronze, Silver and Gold one clear purpose each before examining Bronze. Develop Silver conformance, Gold shaping and customer-month row design in their own guides.
- **07.03, 07.04:** Develop Silver and Gold as distinct concept collections. Silver: cleaning, standardization, deduplication, keys, grain, conformed entities, identity resolution, historical changes, reconciliation and reuse. Gold: data products, consumer requirements, fact and dimension tables, star schemas, grain, snapshots, aggregation, business logic, and tables versus views. Implement and reconcile Silver conformance and a Gold customer-month product, testing duplicates, missing keys and a late or corrected record. Agree on the proposed grain, keys and period boundaries before building; publish their consumer contract in 07.05. Keep the analytical churn measure for the semantic models topic.
- **07.05:** Explain data quality and contracts: completeness, uniqueness, consistency, freshness, schema, ownership and tests. Introduce operating concerns: lineage, observability, idempotency, recovery, performance and cost. Publish and test the product contract, including grain, keys, freshness, correction behavior, ownership and a deliberate contract failure. Retain the tested product as the semantic model's input. Share the business row definitions here; implement and test the analytical calculation in the semantic models topic.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
