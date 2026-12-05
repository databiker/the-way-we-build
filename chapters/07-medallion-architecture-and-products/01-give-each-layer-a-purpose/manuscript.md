# Give each layer a purpose

**Status:** Draft outline

Meet the medallion architecture and its source-aligned Bronze layer.

### 07.01 · Medallion architecture

Raw materials arrive, are cleaned and sorted, then become useful finished goods. Organize data by the responsibility each layer serves. Bronze preserves source-oriented data, Silver establishes reusable conformed data, and Gold prepares products for specific consumption needs. Exact implementations vary.

Trace a customer dataset through the three layers. Identify which transformations belong at each boundary and why.

Layers are responsibilities, not just folder names.

Before choosing a destination for the customer data, ask what one row means. Agree on customer identity, month boundaries and how a late or corrected source record should affect that row. Use a tiny expected customer-month table to make grain visible before naming it formally in the contract lesson. Keep the churn ratio and filter-sensitive measure for Chapter 8.

### 07.02 · Bronze: preserve the source

The receiving area labels incoming crates and records where and when they arrived. Keep a dependable record of source-oriented information. Bronze is typically the first layer used for ingestion or source-aligned access. Preserve required provenance and avoid premature business-specific transformations.

Inspect a Bronze table or shortcut. Verify source identity, expected schema, freshness and access method against its intended contract.

Preserve what downstream engineering needs to reproduce the source.

[Chapter overview](../README.md) · [Next section](../02-conform-and-publish-shared-data/manuscript.md)
