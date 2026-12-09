# Research · Why combine a lake and a warehouse?

[Guide 02.10](README.md)

## Evidence

Checked 9 December 2026 for Microsoft Fabric.

- Microsoft Learn, [What is a lakehouse in Microsoft Fabric?](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview), updated 2 September 2026, opening, “Work with lakehouse data” and “Lakehouse SQL analytics endpoint.” One lakehouse supports varied files and the preparation and SQL analysis of Delta tables. A warehouse is optional. The source files and derived table are distinct, even though analysts can query that table directly.
- Microsoft Learn, [Lakehouse and Delta Lake tables](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables), updated 4 August 2026, opening and “What are Delta Lake tables?” Delta is the default format and supports transactional consistency. That guarantee does not decide whether two notices represent the same event.

## Worked example

Continue [02.09](../03-what-is-a-data-warehouse/research.md) with a May departure list only. One customer number identifies one person. The team verifies that the two notices for 17 refer to the same cancellation. Three files yield two departing customers (17 and 42). A customer with an active membership has no departure here. This is a fictional paper trace, with no tenant or live query.

## Shared evidence

- [Enter the Fabric world](../../01-fabric-ecosystem/01-what-is-microsoft-fabric/research.md)
