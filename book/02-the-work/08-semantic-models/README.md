# Semantic models

Establish business meaning, relationships, measures, DAX and Direct Lake, then trace and verify a model.

## Guides

- [08.01 · What are semantics?](08.01-what-are-semantics.md)
- [08.08 · What is a business definition?](08.08-what-is-a-business-definition.md)
- [08.02 · What is a semantic model?](08.02-what-is-a-semantic-model.md)
- [08.03 · Facts, dimensions and relationships](08.03-facts-dimensions-and-relationships.md)
- [08.09 · What is a star schema?](08.09-what-is-a-star-schema.md)
- [08.10 · What is relationship cardinality?](08.10-what-is-relationship-cardinality.md)
- [08.11 · How do filters propagate?](08.11-how-do-filters-propagate.md)
- [08.12 · What are hierarchies and attributes?](08.12-what-are-hierarchies-and-attributes.md)
- [08.04 · Measures and DAX](08.04-measures-and-dax.md)
- [08.13 · What is a calculated column versus a measure?](08.13-what-is-a-calculated-column-versus-a-measure.md)
- [08.14 · What is row context?](08.14-what-is-row-context.md)
- [08.15 · What is filter context?](08.15-what-is-filter-context.md)
- [08.16 · What does CALCULATE do?](08.16-what-does-calculate-do.md)
- [08.17 · Why do measure totals sometimes look wrong?](08.17-why-do-measure-totals-sometimes-look-wrong.md)
- [08.18 · What is time intelligence?](08.18-what-is-time-intelligence.md)
- [08.19 · How do we reuse measure definitions?](08.19-how-do-we-reuse-measure-definitions.md)
- [08.20 · What is Import mode?](08.20-what-is-import-mode.md)
- [08.21 · What is DirectQuery?](08.21-what-is-directquery.md)
- [08.05 · What is Direct Lake?](08.05-what-is-direct-lake.md)
- [08.22 · What is a composite model?](08.22-what-is-a-composite-model.md)
- [08.23 · What are partitions and refresh?](08.23-what-are-partitions-and-refresh.md)
- [08.24 · How does Direct Lake see a data change?](08.24-how-does-direct-lake-see-a-data-change.md)
- [08.25 · What is TMDL and what is PBIP?](08.25-what-is-tmdl-and-what-is-pbip.md)
- [08.26 · What is XMLA?](08.26-what-is-xmla.md)
- [08.27 · How do row-level and object-level security work?](08.27-how-do-row-level-and-object-level-security-work.md)
- [08.28 · What happens when a model query runs?](08.28-what-happens-when-a-model-query-runs.md)
- [08.29 · How do we test a semantic model?](08.29-how-do-we-test-a-semantic-model.md)
- [08.30 · How do semantic model changes get released?](08.30-how-do-semantic-model-changes-get-released.md)
- [08.06 · Work order 05: Model the business](08.06-work-order-05-model-the-business.md)
- [08.07 · Trace the model to its sources](08.07-trace-the-model-to-its-sources.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **08.01, 08.02, 08.03:** Start with semantics: entities, attributes, relationships, terminology, business definitions, metrics, time and ambiguity. Then explain the semantic model, model tables, facts and dimensions, relationships, cardinality, filter propagation, hierarchies and metadata. Explain the role of a semantic model and identify facts, dimensions and relationships for the churn example. Keep the focus on business meaning before introducing calculations and storage modes.
- **08.04, 08.05:** Build understanding of DAX: measures versus calculated columns, aggregations, row context, filter context, CALCULATE, ratios, totals, time intelligence and measure composition. Compare Import, DirectQuery, Direct Lake and composite storage modes. Implement the agreed churn measure, test totals and filtered edge cases against independent expectations, and justify a supported storage mode. Leave the complete model work order and dependency verification to 08.06 and 08.07.
- **08.06, 08.07:** Explain model engineering: definitions and partitions, TMDL, PBIP, XMLA, row/object-level security, identity, query execution, memory and refresh, source control, deployment, parity, regression testing and lineage. Apply these in the model work order. Build and query the model; demonstrate parity, filter behavior and allowed/denied access, then trace a result to source evidence. Keep natural-language access and agent evaluation for AI-ready data and data agents.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
