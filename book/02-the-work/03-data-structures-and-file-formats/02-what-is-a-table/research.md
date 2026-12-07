# Research · What is a table?

[Guide 02.05](README.md)

Verified 2026-12-05 by opening the official sources below. Fabric claims concern the current service documentation, not a pinned tenant build. No live Fabric tenant was used. Practice names, rows and before/after counts are constructed teaching inputs.

- **Table structure and physical representation.** The explorer source above supports viewing rows, columns and data types. Delta Lake project, [FAQ](https://docs.delta.io/delta-faq/#what-format-does-delta-lake-use-to-store-data), “What format does Delta Lake use to store data?”: Parquet data plus a transaction log tracking committed changes. Limit: schema/type structure and row counts do not establish business grain, uniqueness or churn; the practice source description explicitly supplies one-row-per-customer meaning. No log manipulation or Delta feature/version compatibility claim is needed.
- **Exercise design.** `COUNT(*)` over the three supplied rows yields 3; bracketed two-part names use the confirmed endpoint schema and table name. Microsoft, [Reserved keywords (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/reserved-keywords-transact-sql?view=sql-server-ver17), introduction and reserved list, applies to Fabric SQL analytics endpoints and lists ROWCOUNT; delimit the alias as `[RowCount]`. This is a proposed introductory read query, not a tenant test. Distinguish a schema namespace (`dbo`) from row structure. Preserve the outline's sample-query, schema inspection, row-count and row-meaning outcomes.

## Shared evidence

- [Find the customer data](../../02-data-storage/06-what-is-a-lakehouse/research.md)
