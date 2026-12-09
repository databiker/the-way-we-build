# Research · What is a table?

[Guide 02.05](README.md)

Verified 2026-12-09 against Microsoft Learn. The SQL references use the ver17 documentation view and explicitly include SQL analytics endpoints in Microsoft Fabric.

- [Tables](https://learn.microsoft.com/en-us/sql/relational-databases/tables/tables?view=sql-server-ver17), opening definition and employee example. Rows collect records and columns describe fields. The issuer supplies the one-business-per-row rule. The grid cannot guarantee compliance.
- [COUNT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/functions/count-transact-sql?view=sql-server-ver17), Arguments, asterisk. A repeat counts again. [Reserved keywords](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/reserved-keywords-transact-sql?view=sql-server-ver17), ROWCOUNT, checked 2026-12-05, explains the delimited alias.
- [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), updated 2026-11-09, table preview and Table overview (preview). The Columns card includes names and types. Availability depends on the current Fabric experience. No tenant was tested.
- The three text fields and business records are constructed for dbo.BusinessCustomers, separate from the [endpoint example](../../02-data-storage/07-what-is-a-sql-analytics-endpoint/). Two West entries plus one East entry give three rows. Repeating C102 adds one row and no business. A count alone cannot prove completeness or churn.
- The earlier manuscript’s physical storage detail belongs with [Delta Lake](../10-what-is-delta-lake/). The Delta project [FAQ](https://docs.delta.io/delta-faq/#what-format-does-delta-lake-use-to-store-data), storage format, verified 2026-12-05, describes Parquet and the transaction log. No file inspection is required here.
