# Measures and DAX

**Guide ID:** 08.04

**Status:** Draft outline

Use DAX and understand the role of Direct Lake.

Our dictionary defines how to calculate churn for the selected region and month, rather than storing one static answer for every question. Measures express calculations that respond to analytical context. DAX is the formula language used for explicit measures and other expressions in Power BI semantic models. Measures are evaluated in the current filter context.

Create a small churn measure with test data. Compare total, region and month results to independently calculated expectations.

Define and test the business calculation, not just its syntax.

Use the agreed customer-month definitions to specify lost customers, eligible customers, period and exclusions before writing DAX. Work through one tiny case by hand, then test totals, region/month filters, an empty denominator and a corrected period. State the expected behavior and comparison tolerance in advance. A generated expression that passes syntax checks still has to match those independent answers.

[Topic overview](README.md) · [Supporting research](research/08.04-calculate-and-serve-the-result.md)
