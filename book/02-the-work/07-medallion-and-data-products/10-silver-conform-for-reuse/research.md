# Research · Silver: conform for reuse

[Guide 07.03](README.md)

## Evidence

The [January fixture](../../05-reusable-engineering/practice/02-make-the-implementation-reusable/january.csv) has three customer observations. C101 has the space-padded lowercase region and 10 seats. C102 has mixed-case West and 8 seats. C103 has lowercase east and 5 seats.

In [the teaching transformation](../practice/02-conform-and-publish-shared-data/product.py), `build()` trims and uppercases region, checks allowed values, selects the latest event revision and enforces uniqueness by customer and month. Counting January Silver rows by normalized region and summing their seats yields WEST (2, 18) and EAST (1, 5). These are illustrative consumers of the shared rows. The executable practice publishes a Gold customer-month product. Capitalization and the customer-month grain are choices in this example.
