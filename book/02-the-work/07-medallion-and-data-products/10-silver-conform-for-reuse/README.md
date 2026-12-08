# Silver: conform for reuse

**Guide ID:** 07.03

**Status:** Reviewed

How many customers were in the West in January? How many seats did they have? Both questions depend on what counts as “West.”

![Two January records spell West differently. Silver gives both the same region label and keeps their customer IDs and seat counts. Two reports read those rows to count two customers and add up eighteen seats.](07.03-silver.png)

Silver is where we prepare source records so different reports can use them the same way. To **conform** a field means agreeing on what its values mean and applying that agreement to the data. Here, “West” and “ west ” both name the same region.

Imagine filtering the January source file for exactly “West.” You’d find only C102 and its eight seats. Silver removes the extra spaces and gives both records the label WEST. Now the customer report counts two customers, and the seat report adds 10 + 8. Each report can ask its own question because both start with the same definition of West.

You can trace the two customers in the [January source file](../../05-reusable-engineering/practice/02-make-the-implementation-reusable/january.csv) and see the rule in the [shared transformation](../practice/02-conform-and-publish-shared-data/product.py).

[Topic overview](../README.md) · [Supporting research](research.md)
