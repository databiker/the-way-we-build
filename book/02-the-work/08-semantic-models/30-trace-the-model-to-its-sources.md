# Trace the model to its sources

**Guide ID:** 08.07

**Status:** Draft outline

Start at the churn measure and follow the path through the customer-month table, its transformations and the source customer records to the original storage location. The deployed semantic model is evidence of what the current analytical experience depends on. Trace model partitions and queries through their actual upstream views, tables, transformations and producer artifacts to terminal source requirements. Record business logic, consumers and security contracts; mark unresolved lineage rather than guessing.

Given a small deployed training model and its upstream definitions, draw the dependency chain, record exact source identities and evidence, and flag any link you cannot verify.

Discover what the model actually requires rather than inventing a list of tables.

[Topic overview](README.md) · [Supporting research](research/08.06-build-and-trace-the-model.md)
