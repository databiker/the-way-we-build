# Define the contract

**Status:** Draft outline

Specify grain and the expectations consumers can rely on.

### 07.05 · Data contracts and grain

A product label tells the recipient what is inside and what can be relied on; a ledger entry specifies whether it represents one customer or one customer-month. Consumers need to know exactly what they can depend on. A data contract describes the interface, meaning, expected structure and relevant quality or operational expectations. Grain defines what one record represents.

Check whether your churn table has the intended key and grain. Test duplicates and clarify how missing values or late records are handled.

Define the contract before downstream consumers depend on it.

Publish the agreed contract with its owner, keys, period meaning, freshness expectation and correction behavior. Run checks against the built product and deliberately break one key or freshness expectation. Show which consumer must wait and what evidence permits release. The contract records and tests the design already used to build the product; it must not redefine a failing result as acceptable.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
