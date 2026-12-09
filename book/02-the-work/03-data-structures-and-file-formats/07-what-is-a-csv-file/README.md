# What is a CSV file?

**Guide ID:** 02.12

**Status:** Illustrated draft

The shop’s June shipping file has three lines below the headings. You import it and see only two orders. Did you lose one?

![Four lines of text in orders.csv become a header and two order rows. Order 41 has one box for the front desk. The quoted label for order 42 starts with Lee, Sam on line 3 and continues with Room 5 on line 4. Both lines fit in one cell, with 2 in the Boxes column.](02.12-csv.png)

A **CSV file** stores rows and columns as plain text. CSV stands for [comma-separated values](https://www.rfc-editor.org/rfc/rfc4180.html#section-2). The first line here is a **header**. It names the columns in order. Some CSV files leave it out.

Read line 2. Each comma acts as a **delimiter**, marking the boundary between fields. The three values are `41`, `Front desk` and `1`. The line break ends that record.

Now find the box count for order 42. If you stop at the end of line 3, it looks like the shop left it out.

Follow the gold highlight from the opening double quote on line 3 to the closing one on line 4. **Everything between those quotes belongs to one field.** The comma stays in `Lee, Sam` and the line break puts `Room 5` underneath. Only the comma *after* the closing quote takes you to the next field, `Boxes`.

Both orders made it through. The two boxes on line 4 belong to order 42.

Imagine moving `Room 5` up beside Sam’s name. The file gets one line shorter. **How many orders would you ship?** Still two.

If an imported row starts with `Room 5` where you expect an order number, check [how the reader handles quoted line breaks](https://learn.microsoft.com/en-us/powerquery-m/csv-document#about) before you change the file.

## Is the grid a registered table?

The grid on the right shows how a CSV reader interprets the text. In a [Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer#file-preview), you can preview `orders.csv` under **Files** and see rows and columns. Previewing the file doesn’t register a table.

If a colleague asks where to find the `dbo.Orders` table, look under **Tables**. The two grids might look identical. **Where you opened the grid tells you what you’re reading.**

[Topic overview](../README.md) · [Supporting research](research.md)
