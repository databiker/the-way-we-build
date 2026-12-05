# Find the customer data

**Status:** Draft outline

Explore lakehouses, tables and shortcuts without copying the source unnecessarily.

### 02.04 · What is a lakehouse?

A warehouse holds both raw crates and organized ledgers that engineers and analysts can work with. A lakehouse brings file storage and structured analytical tables together. A Fabric lakehouse supports files and Delta tables, with Spark for engineering and a SQL analytics endpoint for querying supported tables.

Open a training lakehouse. Identify Files, Tables and the SQL analytics endpoint; query a sample table.

A lakehouse is a place to store and work with data.

### 02.05 · What is a table?

A ledger has consistent columns for customer ID, name and region; each entry follows an agreed structure. Tables organize information into rows and columns. A schema specifies the structure and types. Delta Lake adds transaction-log metadata and table-management capabilities to underlying data files.

Inspect the schema of a sample customer table and count rows. Identify what a single row represents.

A table is more than a folder of files: structure matters.

### 02.06 · What is a shortcut?

A doorway leads to a stockroom owned by another team. We can use its contents without building another stockroom. A OneLake shortcut references data stored somewhere else. Rather than copying a dataset, a shortcut exposes an existing location through the destination item, subject to source support, permissions and authentication.

Identify a supported source and destination; compare the shortcut target with a physically copied table in a sandbox.

Reference data where appropriate; avoid unnecessary copies.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
