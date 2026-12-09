# Research · What is a data warehouse?

[Guide 02.09](README.md)

## Evidence

Checked 9 December 2026 against Microsoft Learn for Warehouse in Microsoft Fabric.

- **Organizing data for analysis.** Microsoft, [Dimensional modeling in Fabric Data Warehouse](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview#star-schema-design), introduction, “Star schema design” and “Plan for a data warehouse.” Teams load and update related tables so analysts can filter, group and summarize records. A star schema is one recommended design. The illustration shows a single table sufficient for one question, without prescribing a schema.
- **Preparation and queries.** Microsoft, [What is Fabric Data Warehouse?](https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehousing), opening capabilities and “Warehouse or lakehouse.” Fabric supports loading and transforming data and querying it with Transact-SQL. Other systems can query tables too. The arrow describes work a team arranges and does not require a separate lake.
- **Counting rows.** Microsoft, [COUNT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/functions/count-transact-sql?view=sql-server-ver17#arguments), “Arguments,” asterisk entry. A row count includes duplicates. It measures customers here only because each customer appears once in the selected month.

## Worked example

In this fictional May, each customer has one membership. “Left” means it ended that month. Ava and Mia qualify, Ben does not. Duplicating Ava’s row gives three matches for two people. This is a hand check of the picture, with no live query.

## Shared evidence

- [Enter the Fabric world](../../01-fabric-ecosystem/01-what-is-microsoft-fabric/research.md)
