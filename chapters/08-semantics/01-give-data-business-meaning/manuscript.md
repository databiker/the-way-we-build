# Give data business meaning

**Status:** Draft manuscript

The leader asks, “What was churn in February?” The ledger has rows, but the answer still needs an agreed question.

### 08.01 · What are semantics?

Our dictionary defines **customer churn** for this exercise as lost customer-month observations divided by eligible customer-month observations in the selected context. Unknown current observations are excluded. The same customer can contribute once in each eligible month; across several months this is a pooled customer-month rate, not distinct customers over the whole interval. It is not seat churn, revenue churn or an average of regional percentages.

Compute corrected February by hand: three eligible, two lost, rate two-thirds. West has two eligible and one lost, rate one-half. East has one and one, rate one. Before the correction, only two current observations were known, giving one-half overall. January and empty March have zero eligibility, so the displayed rate must be blank rather than 0%.

Those are our local business choices. **Semantics** makes their meaning explicit. Ask a peer whether adding West's 50% and East's 100% and dividing by two gives the total. It gives 75%, which weights regions equally rather than eligible observations. Our required total is 66.67%.

### 08.02 · What is a semantic model?

Picture a librarian who connects ledgers to their dictionary. A Power BI **semantic model** holds tables, relationships, calculations and metadata and can serve multiple consumers. It is not an AI agent; the coding agent may help build it, and the data agent later asks it questions. [Microsoft: semantic models](https://learn.microsoft.com/en-us/power-bi/connect-data/service-datasets-understand)

For the **connected Fabric build**, use Power BI Desktop with Import over the verified Chapter 7 lakehouse SQL analytics endpoint. Record Desktop version, endpoint server/database and training identity; the organizer verifies endpoint read, publishing and refresh permissions. In Get data > SQL Server, enter the endpoint's supplied SQL connection details, choose Import and Microsoft organizational authentication, then select dbo.ch07_customer, dbo.ch07_month and dbo.ch07_gold. Rename them Customer, Month and CustomerMonth. Confirm the actual server/database/table steps in Power Query; no CSV source should remain on this route. [Microsoft: SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)

Set identifier/month/region/status columns to text, flags to whole numbers and seats to nullable whole number. Remove guessed relationships before the next lesson. After Chapter 7's successful write, refresh and compare all six fact rows with the independent records. Record refresh time and source version; Import does not automatically reflect later table writes.

Without a tenant, the **local model rehearsal** imports the exported customers.csv, months.csv and gold.csv through Text/CSV with identical names/types. It practices modeling but does not demonstrate the connected Fabric path. Record the route. Six facts justify a simple Import choice without assuming Direct Lake configuration.

### 08.03 · Facts, dimensions and relationships

CustomerMonth is the fact ledger at customer-month grain. Customer has three unique customer IDs and their fixed region; Month has three unique month labels including empty March. These are **dimensions**, the categories by which we filter facts.

In Model view create Customer[customer_id] one-to-many CustomerMonth[customer_id], and Month[month] one-to-many CustomerMonth[month], active with single filter direction from dimension to fact. Confirm key uniqueness and matching text types. Hide the fact's duplicate region/month filtering fields from report use; use Customer[region] and Month[month] for selections. This fixture assumes region is stable. A moving customer would need an explicit historical-region design, not an accidental current-region rewrite. [Microsoft: star schemas](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema) · [Relationships](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand)

Select West and February on a test report and inspect the two fact rows. If East remains or rows multiply, fix relationships before writing ratios. We now know how filters should reach the ledger.

[Chapter overview](../README.md) · [Next section](../02-calculate-and-serve-the-result/manuscript.md)

