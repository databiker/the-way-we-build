# Semantic models

Establish business meaning, relationships, measures, DAX and Direct Lake, then trace and verify a model.

## Guides

1. [What are semantics?](01-what-are-semantics.md)
2. [What is a business definition?](02-what-is-a-business-definition.md)
3. [What is a semantic model?](03-what-is-a-semantic-model.md)
4. [Facts, dimensions and relationships](04-facts-dimensions-and-relationships.md)
5. [What is a star schema?](05-what-is-a-star-schema.md)
6. [What is relationship cardinality?](06-what-is-relationship-cardinality.md)
7. [How do filters propagate?](07-how-do-filters-propagate.md)
8. [What are hierarchies and attributes?](08-what-are-hierarchies-and-attributes.md)
9. [Measures and DAX](09-measures-and-dax.md)
10. [What is a calculated column versus a measure?](10-what-is-a-calculated-column-versus-a-measure.md)
11. [What is row context?](11-what-is-row-context.md)
12. [What is filter context?](12-what-is-filter-context.md)
13. [What does CALCULATE do?](13-what-does-calculate-do.md)
14. [Why do measure totals sometimes look wrong?](14-why-do-measure-totals-sometimes-look-wrong.md)
15. [What is time intelligence?](15-what-is-time-intelligence.md)
16. [How do we reuse measure definitions?](16-how-do-we-reuse-measure-definitions.md)
17. [What is Import mode?](17-what-is-import-mode.md)
18. [What is DirectQuery?](18-what-is-directquery.md)
19. [What is Direct Lake?](19-what-is-direct-lake.md)
20. [What is a composite model?](20-what-is-a-composite-model.md)
21. [What are partitions and refresh?](21-what-are-partitions-and-refresh.md)
22. [How does Direct Lake see a data change?](22-how-does-direct-lake-see-a-data-change.md)
23. [What is TMDL and what is PBIP?](23-what-is-tmdl-and-what-is-pbip.md)
24. [What is XMLA?](24-what-is-xmla.md)
25. [How do row-level and object-level security work?](25-how-do-row-level-and-object-level-security-work.md)
26. [What happens when a model query runs?](26-what-happens-when-a-model-query-runs.md)
27. [How do we test a semantic model?](27-how-do-we-test-a-semantic-model.md)
28. [How do semantic model changes get released?](28-how-do-semantic-model-changes-get-released.md)
29. [Work order 05: Model the business](29-work-order-05-model-the-business.md)
30. [Trace the model to its sources](30-trace-the-model-to-its-sources.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **08.01, 08.02, 08.03:** Start with semantics: entities, attributes, relationships, terminology, business definitions, metrics, time and ambiguity. Then explain the semantic model, model tables, facts and dimensions, relationships, cardinality, filter propagation, hierarchies and metadata. Explain the role of a semantic model and identify facts, dimensions and relationships for the churn example. Keep the focus on business meaning before introducing calculations and storage modes.
- **08.04, 08.05:** Build understanding of DAX: measures versus calculated columns, aggregations, row context, filter context, CALCULATE, ratios, totals, time intelligence and measure composition. Compare Import, DirectQuery, Direct Lake and composite storage modes. Implement the agreed churn measure, test totals and filtered edge cases against independent expectations, and justify a supported storage mode. Leave the complete model work order and dependency verification to 08.06 and 08.07.
- **08.06, 08.07:** Explain model engineering: definitions and partitions, TMDL, PBIP, XMLA, row/object-level security, identity, query execution, memory and refresh, source control, deployment, parity, regression testing and lineage. Apply these in the model work order. Build and query the model; demonstrate parity, filter behavior and allowed/denied access, then trace a result to source evidence. Keep natural-language access and agent evaluation for AI-ready data and data agents.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
