# What does one row represent?

**Guide ID:** 02.23

**Status:** Illustrated draft

Sam placed three orders worth $70 in all. The shop’s report lists exactly those three orders, each against the right customer. Why does it show **$100**?

![Customer 07, Sam Lee, appears once on the customer card. A bracket groups orders 41 and 42, worth $20 and $10, into one $30 June row. Order 43 alone makes up July’s $40 row.](02.23-row-grain.png)

The [**grain** of a table](https://www.kimballgroup.com/2008/11/fact-tables/) is what one row represents. Before you count rows or combine tables, ask the person who supplies the data to finish the sentence **“One row represents …”**

Here’s how the shop answers for the three tables in the picture. Each shows just customer `07`.

- **Customer card** — One row represents one customer. Sam appears once.
- **Order sheet** — One row represents one transaction, a whole order here. Sam appears three times.
- **Monthly table** — One row represents one customer in one calendar month in which they placed an order. Sam appears twice.

Follow the bracket. Orders 41 and 42 belong to the same customer in June 2026, so the shop [groups them together](https://www.postgresql.org/docs/19/queries-table-expressions.html#QUERIES-GROUP). Their values add up to $30. Order 43 starts a new **customer-month** in July.

## Where did the extra $30 come from?

The report [joined the order and monthly tables](https://www.postgresql.org/docs/19/queries-table-expressions.html#QUERIES-JOIN) by matching each order to the row with the same customer ID and calendar month. That put June’s entire $30 beside order 41 **and** beside order 42. July’s $40 appeared just once.

Then the report added up that new column. Two lots of $30 plus $40 made $100. **Every match was right. The report counted June twice.**

Add the three order values on the clipboard or the two totals on the calendar. Either way, you get $70.

When you publish a [Gold table](../../07-medallion-and-data-products/17-gold-build-a-data-product/) for others to use, tell them what one row represents. In the [semantic model](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema#measures), where you define calculations for reports, test the total with a repeat buyer like Sam. **If you tested only July, both calculations would give you $40.**

[Topic overview](../README.md) · [Supporting research](research.md)
