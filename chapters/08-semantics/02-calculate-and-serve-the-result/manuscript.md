# Calculate and serve the result

**Status:** Draft outline

Use DAX and understand the role of Direct Lake.

### 08.04 · Measures and DAX

Our dictionary defines how to calculate churn for the selected region and month, rather than storing one static answer for every question. Measures express calculations that respond to analytical context. DAX is the formula language used for explicit measures and other expressions in Power BI semantic models. Measures are evaluated in the current filter context.

Create a small churn measure with test data. Compare total, region and month results to independently calculated expectations.

Define and test the business calculation, not just its syntax.

### 08.05 · What is Direct Lake?

The librarian reads from the shared warehouse instead of maintaining a full separate copy of every ledger. Direct Lake is a semantic model storage mode for Fabric data. Direct Lake accesses supported Delta-backed data in OneLake without the conventional Import-mode duplication step; behavior and limitations depend on model configuration.

Identify the storage mode and source tables in a training model. Test the supported access path and required refresh or framing behavior.

Choose a storage mode that fits the data and consumption needs.

[Chapter overview](../README.md) · [Next section](../03-build-and-trace-the-model/manuscript.md)
