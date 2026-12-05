# Give data business meaning

**Status:** Draft manuscript

The leader asks, “What was churn in February?” The ledger has rows, but the answer still needs an agreed question.

### 08.01 · What are semantics?

Our dictionary defines **customer churn** for this exercise as lost customer-month observations divided by eligible customer-month observations in the selected context. Unknown current observations are excluded. The same customer can contribute once in each eligible month; across several months this is a pooled customer-month rate, not distinct customers over the whole interval. It is not seat churn, revenue churn or an average of regional percentages.

Compute corrected February by hand: three eligible, two lost, rate two-thirds. West has two eligible and one lost, rate one-half. East has one and one, rate one. Before the correction, only two current observations were known, giving one-half overall. January and empty March have zero eligibility, so the displayed rate must be blank rather than 0%.

Those are our local business choices. **Semantics** makes their meaning explicit. Ask a peer whether adding West's 50% and East's 100% and dividing by two gives the total. It gives 75%, which weights regions equally rather than eligible observations. Our required total is 66.67%.

### 08.02 · What is a semantic model?

Picture a librarian who connects ledgers to their dictionary. A Power BI **semantic model** holds tables, relationships, calculations and metadata and can serve multiple consumers. It is not an AI agent; the coding agent may help build it, and the data agent later asks it questions. [Microsoft: semantic models](https://learn.microsoft.com/en-us/power-bi/connect-data/service-datasets-understand)

For this small build, use the Chapter 7 exports as an Import model in Power BI Desktop. Install the supported Desktop version, record it, and choose Get data > Text/CSV for customers.csv, months.csv and gold.csv in your generated output folder. Load them as Customer, Month and CustomerMonth. Set identifier/month/region/status columns to text, flags to whole numbers and seats to nullable whole number. Remove any automatically guessed relationships before configuring the next lesson. Import is sufficient for these six facts; it also gives a runnable model path without assuming Direct Lake configuration.

### 08.03 · Facts, dimensions and relationships

CustomerMonth is the fact ledger at customer-month grain. Customer has three unique customer IDs and their fixed region; Month has three unique month labels including empty March. These are **dimensions**, the categories by which we filter facts.

In Model view create Customer[customer_id] one-to-many CustomerMonth[customer_id], and Month[month] one-to-many CustomerMonth[month], active with single filter direction from dimension to fact. Confirm key uniqueness and matching text types. Hide the fact's duplicate region/month filtering fields from report use; use Customer[region] and Month[month] for selections. This fixture assumes region is stable. A moving customer would need an explicit historical-region design, not an accidental current-region rewrite. [Microsoft: star schemas](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema) · [Relationships](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand)

Select West and February on a test report and inspect the two fact rows. If East remains or rows multiply, fix relationships before writing ratios. We now know how filters should reach the ledger.

[Chapter overview](../README.md) · [Next section](../02-calculate-and-serve-the-result/manuscript.md)

