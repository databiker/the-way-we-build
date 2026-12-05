# Chapter 7 · Medallion architecture and products

**Draft lesson outline.** The reader can bring data into the platform. Organize it into source-aligned, shared conformed and consumption-ready layers with clear responsibilities, grain and contracts.

**Learner's question:** How do raw records become a churn data product?

### 07.01 · Medallion architecture

**Teaching point:** Organize data by the responsibility each layer serves.

**Definition:** Bronze preserves source-oriented data, Silver establishes reusable conformed data, and Gold prepares products for specific consumption needs. Exact implementations vary.

**Story example:** Raw materials arrive, are cleaned and sorted, then become useful finished goods.

**Practical check:** Trace a customer dataset through the three layers. Identify which transformations belong at each boundary and why.

**Takeaway:** Layers are responsibilities, not just folder names.

### 07.02 · Bronze: preserve the source

**Teaching point:** Keep a dependable record of source-oriented information.

**Definition:** Bronze is typically the first layer used for ingestion or source-aligned access. Preserve required provenance and avoid premature business-specific transformations.

**Story example:** The receiving area labels incoming crates and records where and when they arrived.

**Practical check:** Inspect a Bronze table or shortcut. Verify source identity, expected schema, freshness and access method against its intended contract.

**Takeaway:** Preserve what downstream engineering needs to reproduce the source.

### 07.03 · Silver: conform for reuse

**Teaching point:** Turn disparate sources into consistent, reusable information.

**Definition:** Silver applies agreed cleaning, standardization and conformance so downstream products can share trusted entities and attributes.

**Story example:** The sorting room standardizes labels and resolves duplicate customer identities before distributing materials to product makers.

**Practical check:** Work order 03: conform sample customer records. Validate key uniqueness, expected mappings, null handling and reconciliation with source data.

**Takeaway:** Shared business foundations should not be reimplemented for every report.

### 07.04 · Gold: build a data product

**Teaching point:** Prepare data for a defined consumer and purpose.

**Definition:** Gold exposes consumption-ready tables or views at an intentional grain, with business logic placed according to architectural boundaries.

**Story example:** A finished product leaves the workshop with a defined purpose, specifications and known quality checks.

**Practical check:** Work order 04: design a customer churn product. Document grain, inputs, business definitions, freshness and test cases.

**Takeaway:** A Gold product is designed for consumption, not just another transformed table.

### 07.05 · Data contracts and grain

**Teaching point:** Consumers need to know exactly what they can depend on.

**Definition:** A data contract describes the interface, meaning, expected structure and relevant quality or operational expectations. Grain defines what one record represents.

**Story example:** A product label tells the recipient what is inside and what can be relied on; a ledger entry specifies whether it represents one customer or one customer-month.

**Practical check:** Check whether your churn table has the intended key and grain. Test duplicates and clarify how missing values or late records are handled.

**Takeaway:** Define the contract before downstream consumers depend on it.

**Bridge to [Chapter 8](08-semantics.md).** How should the team calculate churn consistently?
