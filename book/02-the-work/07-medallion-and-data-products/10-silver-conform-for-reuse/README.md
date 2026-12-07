# Silver: conform for reuse

**Guide ID:** 07.03

**Status:** Illustrated draft

How many customers were in the West in January? How many seats did they have? Both questions depend on what counts as “West.”

![Two January records spell West differently. Silver gives both the same region label and keeps their customer IDs and seat counts. Two reports read those rows to count two customers and add up eighteen seats.](07.03-silver.png)

In the source file, one customer’s region is written as “West.” Another’s is lowercase with a space on each side. Group the original rows by their exact labels and the two customers land in separate groups.

In Silver, we **conform** the region by applying one agreed rule to every row. Here we trim the spaces and use uppercase letters. Each row still describes one customer in one month. A report can count the customers or add their seats without having to decide again which spellings mean West.

In the [January practice file](../../05-reusable-engineering/practice/02-make-the-implementation-reusable/january.csv), try the same two questions for EAST. You should find one customer with five seats. The [shared transformation](../practice/02-conform-and-publish-shared-data/product.py) applies the region rule before it builds the Gold product.

[Topic overview](../README.md) · [Supporting research](research.md)
