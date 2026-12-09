# What is a data warehouse?

**Guide ID:** 02.09

**Status:** Illustrated draft

“How many customers left in May?” Next month someone will ask about June. How much of May’s work can you use again?

A **data warehouse** stores data in [tables organized for analysis](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview#star-schema-design). A team can prepare customer records once and use the same rules as each new month arrives.

![Customer records become a warehouse table with one May row each for Ava, Ben and Mia. The SQL query counts the two highlighted rows marked Left, excluding Ben’s Active row.](02.09-data-warehouse.png)

Look at the **Prepare** arrow. For this report, the team gives each customer one row per month. Each has one membership. The team marks a row **Left** if the membership ended that month.

Follow the **SQL** arrow. SQL is a [language for asking questions of tables](https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehousing). Keep the May rows marked **Left** and count them. Ava and Mia qualify. Ben is still active. That gives **two customers**.

What if Ava’s row appeared twice? You’d [count three matching rows](https://learn.microsoft.com/en-us/sql/t-sql/functions/count-transact-sql?view=sql-server-ver17#arguments) for two people. The answer depends on what the team did at the first arrow.

For June, the analyst can change the month and reuse the question. To see departures by region, the analyst could match each customer to a region in a second table. **The same prepared records can answer a new question.**

A [lake](../02-what-is-a-data-lake/) can keep the original files alongside prepared data. The warehouse gives analysts tables arranged for recurring questions. [Can we combine those strengths?](../04-why-combine-a-lake-and-a-warehouse/)

[Topic overview](../README.md) · [Supporting research](research.md)
