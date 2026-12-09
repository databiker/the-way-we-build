# Research · What is a lakehouse?

[Guide 02.04](README.md)

## Research · Find the customer data

Verified 2026-12-05 by opening the official sources below. Fabric claims concern the current service documentation, not a pinned tenant build. No live Fabric tenant was used. Practice names, rows and before/after counts are constructed teaching inputs.

## 02.04 · What is a lakehouse?

- **Lakehouse and engines.** Microsoft, [What is a lakehouse?](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview), introduction, “Work with lakehouse data” and “Lakehouse SQL analytics endpoint”: combines files and analytical tables in OneLake, with Spark processing and an automatically provisioned SQL endpoint. Limit: do not imply all Files entries are registered SQL tables or require Spark knowledge here.
- **Explorer and table location.** Microsoft, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), “Tables,” “Table and file views” and “Files”: tables may be organized by schema; table preview and underlying-file view differ from Files-area navigation. CSV previews can also look tabular. Limit: preview appearance alone does not establish Delta table registration. Avoid making the preview Table Overview feature a prerequisite.
- **SQL surface.** Microsoft, [What is the SQL analytics endpoint for a lakehouse?](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint), introduction, “What you can do” and “Access the SQL analytics endpoint”: read-only over Delta data; workspace endpoint item shares the lakehouse name; query editor supports T-SQL. Limit: the read-only claim applies to underlying table rows, not a prohibition on SQL metadata objects such as views. Table availability and permissions require confirmation in a tenant.

## 02.05 · What is a table?

[Guide-specific findings](../../03-data-structures-and-file-formats/02-what-is-a-table/research.md)

## 02.06 · What is a shortcut?

[Guide-specific findings](../../03-data-structures-and-file-formats/12-what-is-a-shortcut/research.md)

## Exercise and alignment limits

- The practice source starts with three synthetic customer rows. The separate copy retains those rows while the source gains a fourth; a subsequent source read is explicitly assumed. This checks reference-versus-copy reasoning without a tenant mutation or measured propagation claim. Equal counts cannot prove lineage or content equality.
- The optional live route needs an organizer-provided lakehouse, synthetic table, existing shortcut, separate copy and read access through the relevant surfaces. No setup, access repair or source write is assigned. Record actual counts and unknowns; paper reasoning cannot establish live navigation or authorization.
- Retain the existing lakehouse, table, shortcut, query and comparison learning intent while making the activities possible before Chapter 3. The final trace demonstrates the chapter outcome; it leaves identity and shortcut creation to Chapter 3, Spark implementation to Chapter 6 and churn/business semantics to later chapters. No other canonical artifact needs a content change.

## Illustrated draft · 2026-12-09

Reopened the Microsoft overview and explorer documentation above. The overview supports combined file storage and table queries. The explorer’s Files and Tables sections confirm that a CSV preview can resemble a table and that schemas are optional.

- Microsoft, [Implement medallion lakehouse architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture), layers and deployment patterns. Bronze can contain tables or files. The illustration groups stages conceptually. Implementations can span multiple items. The signs imply no benchmark, fixed cost saving or automatic preparation.
- Microsoft, [OneLake shortcuts](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts) and [same-tenant shortcut](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/create-onelake-shortcut), result in Explorer. Shortcut Type in properties identifies a reference. A preview cannot establish storage location or authorization.

The May notices and incoming customer list are separate fictional examples. The earlier exercise notes preserve the downstream comparison with CustomersSnapshot. The current page requires no tenant, mutation, setup, or live navigation. The next guide owns endpoint access and write boundaries.
