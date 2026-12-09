# What is a table? · 02.05

#101 in #251 · work-order-101-table · no prior PR on claim.

A table organizes records in rows with the same named columns. [Evidence](../research.md) supports a lookup by reading across one record and down one field. Use a separate business list, dbo.BusinessCustomers, so Ava’s two-column list remains intact. The learner should be able to tell which company goes with East and why counting rows alone cannot identify the companies.

## Annotated ledger

Use precise editable assembly for the intersection. Show CustomerId, CustomerName and Region on worn paper. Mark the Summit Coffee row in blue, Region in gold and circle East at their crossing. Label Row, Column and Cell beside the corresponding parts. Keep the other two records legible for a second lookup.

Inspected the original reasoning-effort-slide.webp for identity, parquet-slide.png for legible table geometry and data-lake-slide.webp for the landscape treatment in design/references at dd8567ed220ac048cc761abcc38661ec256bc62d. The template at that revision used the same background, owl and shelf, scroll and fonts now in [design](../../../../../design/). The teaching layer is original SVG. No image generator or interface capture is involved.

From the repository root run scripts/assemble_guide.py with this folder’s composition.json and --out page.svg using Python 3. For Inkscape 1.4, declare the XLink namespace on the root, change href attributes to xlink:href and use the installed Liberation Serif family in place of the Storybook alias. Export the page as PNG at its native 1672 × 941 size.
