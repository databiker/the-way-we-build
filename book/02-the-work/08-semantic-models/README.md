# Semantic models

Establish business meaning, relationships, measures, DAX and Direct Lake, then trace and verify a model.

## Guides

- [08.01 · What are semantics?](08.01-what-are-semantics.md)
- [08.02 · What is a semantic model?](08.02-what-is-a-semantic-model.md)
- [08.03 · Facts, dimensions and relationships](08.03-facts-dimensions-and-relationships.md)
- [08.04 · Measures and DAX](08.04-measures-and-dax.md)
- [08.05 · What is Direct Lake?](08.05-what-is-direct-lake.md)
- [08.06 · Work order 05: Model the business](08.06-work-order-05-model-the-business.md)
- [08.07 · Trace the model to its sources](08.07-trace-the-model-to-its-sources.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **08.01, 08.02, 08.03:** Start with semantics: entities, attributes, relationships, terminology, business definitions, metrics, time and ambiguity. Then explain the semantic model, model tables, facts and dimensions, relationships, cardinality, filter propagation, hierarchies and metadata. Explain the role of a semantic model and identify facts, dimensions and relationships for the churn example. Keep the focus on business meaning before introducing calculations and storage modes.
- **08.04, 08.05:** Build understanding of DAX: measures versus calculated columns, aggregations, row context, filter context, CALCULATE, ratios, totals, time intelligence and measure composition. Compare Import, DirectQuery, Direct Lake and composite storage modes. Implement the agreed churn measure, test totals and filtered edge cases against independent expectations, and justify a supported storage mode. Leave the complete model work order and dependency verification to the next guide.
- **08.06, 08.07:** Explain model engineering: definitions and partitions, TMDL, PBIP, XMLA, row/object-level security, identity, query execution, memory and refresh, source control, deployment, parity, regression testing and lineage. Apply these in the model work order. Build and query the model; demonstrate parity, filter behavior and allowed/denied access, then trace a result to source evidence. Keep natural-language access and agent evaluation for AI-ready data and data agents.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
