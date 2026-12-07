# Gold: build a data product

**Guide ID:** 07.04

**Status:** Draft outline

A finished product leaves the workshop with a defined purpose, specifications and known quality checks. Prepare data for a defined consumer and purpose. Gold exposes consumption-ready tables or views at an intentional grain, with business logic placed according to architectural boundaries.

Before choosing a Gold destination, ask what one row means. Use a tiny expected customer-month table to make grain visible. Agree on customer identity, month boundaries and how a late or corrected record should affect that row.

Work order 04: build the small customer-month Gold product over the shared Silver data. Agree on grain, inputs, row meaning, period boundaries, freshness and expected records before implementation. Make the contract concrete in [Data contracts and grain](../22-data-contracts-and-grain/README.md); keep the analytical churn measure for the semantic models topic.

A Gold product is designed for consumption, not just another transformed table.

Use the same fixture to reconcile source, Silver and Gold counts and explain any intentional difference. Introduce a duplicate identity, missing key and corrected record; require the implemented conformance and product logic to produce the agreed result. Contrast shared customer standardization with consumer-specific shaping so a second model can reuse Silver without inheriting an accidental churn-only rule.

Use the [shared practice assets](../practice/02-conform-and-publish-shared-data/), including the independently authored [expected Gold records](../practice/02-conform-and-publish-shared-data/gold_expected.csv) and [uncorrected expected records](../practice/02-conform-and-publish-shared-data/gold_uncorrected_expected.csv), to check the result.

[Topic overview](../README.md) · [Supporting research](research.md)
