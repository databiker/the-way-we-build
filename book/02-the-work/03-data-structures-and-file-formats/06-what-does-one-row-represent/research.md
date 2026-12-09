# Research · What does one row represent?

[Guide 02.23](README.md)

## Evidence

Checked the following primary sources on 2026-12-09.

- **Grain and measures.** Ralph Kimball, [Fact Tables](https://www.kimballgroup.com/2008/11/fact-tables/), 5 November 2008, “Stay True to the Grain” and “Three Kinds of Fact Tables”. Describe the business event a fact row records before choosing its keys. An amount that covers several events can give a misleading sum if stored against each. A whole order is this shop’s transaction. Other systems may record each line. The shop groups only months with orders, unlike Kimball’s full periodic snapshot, which also covers inactivity.
- **Grouping and matching.** PostgreSQL Global Development Group, PostgreSQL 19, [§7.2.3, grouping and the sum example](https://www.postgresql.org/docs/19/queries-table-expressions.html#QUERIES-GROUP) and [§7.2.1.1, qualified joins, INNER JOIN](https://www.postgresql.org/docs/19/queries-table-expressions.html#QUERIES-JOIN). A group produces one summary row for each observed combination of grouping values. An inner join produces a row for every matching pair. With one monthly match per order, the order count holds steady while a monthly amount may recur.
- **Reporting.** Microsoft, [Understand star schema and the importance for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema), updated 30 December 2024, “Dimension tables”, “Fact tables”, “Star schema relevance to Power BI semantic models” and “Measures”. Customer details can describe a business entity. Sales can record events at a consistent grain. A model can define how a report summarizes values. The example joins rows explicitly. A model relationship alone does not imply this joined output. Declaring the grain in [Gold](../../07-medallion-and-data-products/17-gold-build-a-data-product/) and checking a repeat buyer are design recommendations for this collection.

## Worked check

The shop and figures are fictional. Keep [customer 07 and orders 41 and 42](../05-what-is-a-key/), add order 43, and use order values as placed, before any returns. All dates are shop-local in 2026. Group by customer ID and calendar year and month, then match orders on those same fields. An in-memory check in SQLite 3.53.1 reproduced these figures.

| Order | Date | Order value | Monthly total alongside order |
| --- | --- | ---: | ---: |
| 41 | June 4 | $20 | $30 |
| 42 | June 26 | $10 | $30 |
| 43 | July 3 | $40 | $40 |

One customer, three transactions, two customer-months. Both original sums are $70. After the join there are still three orders, but summing the repeated monthly amounts gives $100. The single July row hides the error. This checks the example only. No Fabric deployment or live report was tested.
