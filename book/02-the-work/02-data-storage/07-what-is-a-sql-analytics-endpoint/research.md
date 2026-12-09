# Research · What is a SQL analytics endpoint?

[Guide 02.19](README.md)

## Evidence

Checked Microsoft Learn on 2026-12-09 for a Microsoft Fabric lakehouse and its SQL analytics endpoint.

- Microsoft, [What is the SQL analytics endpoint for a lakehouse?](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint), updated 2026-11-10. Introduction, “Access the SQL analytics endpoint” and “Metadata sync” cover automatic provisioning, shared name, the Warehouse engine and automatic table definition discovery without an import. “What you can do” and “Security” cover permitted reads and the restriction on inserting, updating or deleting Delta rows. Authorized users can still define SQL objects such as views. This is a restriction on the underlying rows through this endpoint. External Spark tables and unsupported schemas are outside the example.
- Microsoft, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), updated 2026-11-09, “Tables”, “Table and file views” and “Files”. A managed Delta table in OneLake has underlying files of its own. A loose CSV in Files does not become that table by sharing its contents.
- Microsoft, [SELECT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17), syntax and clause descriptions. In the pictured two-row example, filtering for 17 and projecting Name yields Ava. Assume an authorized reader, a synchronized managed table and integer ID. The fictional lookup illustrates the query, with no live Fabric execution claimed.
