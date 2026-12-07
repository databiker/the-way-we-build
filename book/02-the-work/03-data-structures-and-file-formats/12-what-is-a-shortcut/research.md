# Research · What is a shortcut?

[Guide 02.06](README.md)

Verified 2026-12-05 by opening the official sources below. Fabric claims concern the current service documentation, not a pinned tenant build. No live Fabric tenant was used. Practice names, rows and before/after counts are constructed teaching inputs.

- **Reference, supported target and limits.** Microsoft, [OneLake shortcuts](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts), “What are shortcuts?”, “Lakehouse,” “Internal OneLake shortcuts,” “External shortcuts” and “Caching”: shortcut and target paths differ; references can target internal OneLake or supported external sources, including ADLS Gen2 and S3. A target move/deletion can break the reference; supported external configurations can cache. Limit: no universal zero-copy-at-every-layer or instantaneous-freshness claim. Use a same-tenant OneLake-to-OneLake table example and do not describe shortcuts as inherently read-only.
- **Table exposure.** Microsoft, [Shortcuts in a lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-shortcuts), introduction and “Where to place shortcuts in a lakehouse”: compatible Delta table shortcuts appear as queryable tables; Files shortcuts do not automatically register tables. Limit: source support and table format matter. The lesson does not teach creation placement rules, which vary with schema features and have inconsistent detail across current overview pages.
- **Inspecting target evidence.** Microsoft, [Quickstart: Get data into OneLake](https://learn.microsoft.com/en-us/fabric/onelake/quickstart-get-data#reuse-the-data-with-a-shortcut-from-a-second-lakehouse), “Reuse the data with a shortcut from a second lakehouse,” steps 9–10: shortcut indicator and Manage shortcut target details. Its preceding table Properties step supports inspecting a copied table's storage location. Limit: follow only inspection of pre-existing objects; do not reproduce the quickstart's creation/upload actions. The target establishes the referenced upstream location, not the upstream table's complete ingestion lineage.
- **Access boundary.** Microsoft, [OneLake shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security), “Accessing shortcuts” and its engine identity exception: access depends on shortcut and target permissions and the access route. Limit: no claim that the signed-in learner's identity is always the target caller. Recognition and target tracing remain here; selecting/configuring identities and proving intended access remain Chapter 3.

## Shared evidence

- [Find the customer data](../../02-data-storage/06-what-is-a-lakehouse/research.md)
