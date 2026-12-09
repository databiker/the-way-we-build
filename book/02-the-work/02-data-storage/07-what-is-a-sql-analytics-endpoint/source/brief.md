# 02.19 · What is a SQL analytics endpoint?

The reader knows CustomerData has Files and Tables. Where can they look up customer 17 without changing the table? Fabric gives a lakehouse a connection for SQL queries. Its SQL engine reads a supported Delta table in place and returns the matching name. The endpoint cannot change those rows.

Use a whole-page watercolor relationship diagram so the lookup window sits directly in front of the ledger. Connect a query for ID 17 through the SQL analytics endpoint to dbo.Customers in the lakehouse. Highlight 17 / Ava among 42 / Mia and show the returned name Ava. Make the read-only boundary explicit. Leave loose files to the text and table internals to the next topic. No interface recognition or live exercise.

Supplied the three approved originals in design/references at dd8567ed220ac048cc761abcc38661ec256bc62d to generation, with reasoning-effort-slide.webp for identity, parquet-slide.png for technical legibility and data-lake-slide.webp for scenic treatment. The owl, shelf and scroll are redrawn within the single candidate image. No shared assets change.
