# Build and trace the model

**Status:** Draft outline

Complete the semantic model work order and follow actual upstream dependencies.

### 08.06 · Work order 05: Model the business

Give the librarian a trustworthy set of ledgers and a shared calculation dictionary. Expose consistent customer churn metrics through a semantic model. Connect the approved Gold product, model relationships, define governed measures and provide understandable metadata.

Acceptance: measures match known cases, filters behave as intended, security is tested, and parity is demonstrated against an agreed reference.

A semantic model is correct when its answers are correct.

### 08.07 · Trace the model to its sources

Start at the churn measure and follow the path through the customer-month table, its transformations and the source customer records to the original storage location. The deployed semantic model is evidence of what the current analytical experience depends on. Trace model partitions and queries through their actual upstream views, tables, transformations and producer artifacts to terminal source requirements. Record business logic, consumers and security contracts; mark unresolved lineage rather than guessing.

Given a small deployed training model and its upstream definitions, draw the dependency chain, record exact source identities and evidence, and flag any link you cannot verify.

Discover what the model actually requires rather than inventing a list of tables.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
