# Give data business meaning

**Status:** Draft outline

Distinguish semantics and semantic models, then connect facts and dimensions.

### 08.01 · What are semantics?

A shared dictionary tells everyone whether a customer, active customer or lost customer means the same thing. Data becomes useful when its business meaning is understood. Semantics describes what entities, attributes, relationships and measures mean in the business, independent of how a particular report displays them.

Write a precise definition of customer churn, including numerator, denominator, period and exclusions. Ask a peer to interpret it.

A metric name is not a business definition.

### 08.02 · What is a semantic model?

A librarian connects ledgers and explains their meaning so different readers can ask consistent questions. A semantic model provides a governed analytical interface to data. A Power BI semantic model defines tables, relationships, calculations and metadata; it can apply security and serve multiple consumption experiences.

Open a training semantic model. Identify its sources, relationships, explicit measures, descriptions and applicable security.

One shared analytical interface can serve many consumers.

### 08.03 · Facts, dimensions and relationships

An order ledger records transactions, while customer and date ledgers provide the categories by which we analyze them. Analytical models separate observations from the things describing them. Facts record events or measurements at a defined grain; dimensions describe entities used to filter or group facts. Relationships define how filters propagate.

Sketch a star schema for customer-month churn. Verify the dimension key uniqueness, fact grain and relationship cardinality.

Understand the grain and filter paths before writing measures.

[Chapter overview](../README.md) · [Next section](../02-calculate-and-serve-the-result/manuscript.md)
