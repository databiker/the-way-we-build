# Chapter 8 · Semantics

**Draft lesson outline.** The reader has a data product and needs to expose consistent churn metrics. Build and test a semantic model, then trace a deployed model back to the actual sources and business rules it relies on.

**Learner's question:** How should the team calculate churn consistently?

### 08.01 · What are semantics?

**Teaching point:** Data becomes useful when its business meaning is understood.

**Definition:** Semantics describes what entities, attributes, relationships and measures mean in the business, independent of how a particular report displays them.

**Story example:** A shared dictionary tells everyone whether a customer, active customer or lost customer means the same thing.

**Practical check:** Write a precise definition of customer churn, including numerator, denominator, period and exclusions. Ask a peer to interpret it.

**Takeaway:** A metric name is not a business definition.

### 08.02 · What is a semantic model?

**Teaching point:** A semantic model provides a governed analytical interface to data.

**Definition:** A Power BI semantic model defines tables, relationships, calculations and metadata; it can apply security and serve multiple consumption experiences.

**Story example:** A librarian connects ledgers and explains their meaning so different readers can ask consistent questions.

**Practical check:** Open a training semantic model. Identify its sources, relationships, explicit measures, descriptions and applicable security.

**Takeaway:** One shared analytical interface can serve many consumers.

### 08.03 · Facts, dimensions and relationships

**Teaching point:** Analytical models separate observations from the things describing them.

**Definition:** Facts record events or measurements at a defined grain; dimensions describe entities used to filter or group facts. Relationships define how filters propagate.

**Story example:** An order ledger records transactions, while customer and date ledgers provide the categories by which we analyze them.

**Practical check:** Sketch a star schema for customer-month churn. Verify the dimension key uniqueness, fact grain and relationship cardinality.

**Takeaway:** Understand the grain and filter paths before writing measures.

### 08.04 · Measures and DAX

**Teaching point:** Measures express calculations that respond to analytical context.

**Definition:** DAX is the formula language used for explicit measures and other expressions in Power BI semantic models. Measures are evaluated in the current filter context.

**Story example:** Our dictionary defines how to calculate churn for the selected region and month, rather than storing one static answer for every question.

**Practical check:** Create a small churn measure with test data. Compare total, region and month results to independently calculated expectations.

**Takeaway:** Define and test the business calculation, not just its syntax.

### 08.05 · What is Direct Lake?

**Teaching point:** Direct Lake is a semantic model storage mode for Fabric data.

**Definition:** Direct Lake accesses supported Delta-backed data in OneLake without the conventional Import-mode duplication step; behavior and limitations depend on model configuration.

**Story example:** The librarian reads from the shared warehouse instead of maintaining a full separate copy of every ledger.

**Practical check:** Identify the storage mode and source tables in a training model. Test the supported access path and required refresh or framing behavior.

**Takeaway:** Choose a storage mode that fits the data and consumption needs.

### 08.06 · Work order 05: Model the business

**Teaching point:** Expose consistent customer churn metrics through a semantic model.

**Definition:** Connect the approved Gold product, model relationships, define governed measures and provide understandable metadata.

**Story example:** Give the librarian a trustworthy set of ledgers and a shared calculation dictionary.

**Practical check:** Acceptance: measures match known cases, filters behave as intended, security is tested, and parity is demonstrated against an agreed reference.

**Takeaway:** A semantic model is correct when its answers are correct.

### 08.07 · Trace the model to its sources

**Teaching point:** The deployed semantic model is evidence of what the current analytical experience depends on.

**Definition:** Trace model partitions and queries through their actual upstream views, tables, transformations and producer artifacts to terminal source requirements. Record business logic, consumers and security contracts; mark unresolved lineage rather than guessing.

**Story example:** Start at the churn measure and follow the path through the customer-month table, its transformations and the source customer records to the original storage location.

**Practical check:** Given a small deployed training model and its upstream definitions, draw the dependency chain, record exact source identities and evidence, and flag any link you cannot verify.

**Takeaway:** Discover what the model actually requires rather than inventing a list of tables.

**Bridge to [Chapter 9](09-ai-ready-data-and-agents.md).** Can I trust the answer to a churn question?
