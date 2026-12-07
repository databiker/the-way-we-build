# Research · What is a notebook?

[Guide 06.01](README.md)

## Research · Read and transform data

Verified 2026-12-05. Evidence is official documentation opened at the linked sections. The synthetic records, limits and engine choice are this book's teaching design.

- **06.01 — Notebook structure.** Microsoft, [Develop, execute, and manage notebooks](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook), “Develop notebooks” and “Use multiple languages”: executable code and text cells; PySpark and Spark SQL supported. Python Software Foundation, [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods), `str.strip` and `str.upper`: supports the literal starter transformation. These are mechanisms, not evidence that a particular exercise ran.
- **06.01 — Resource setup.** Microsoft, [How to use notebooks](https://learn.microsoft.com/en-us/fabric/data-engineering/how-to-use-notebook#notebook-resources), “Built-in resources folder” and note below environment resources: small code/data resources are accessible as files; relative-path limitation for high concurrency. Candidate uses a standard session and `builtin` path and fails if its module is missing. Imported resource placement, session path and pipeline execution remain tenant smoke-test questions.
- **06.01 — Runtime.** Microsoft, [Runtime 2.0](https://learn.microsoft.com/en-us/fabric/data-engineering/runtime-2-0), “Enable Runtime 2.0”: documented GA runtime. The exercise records actual Python/Spark versions and requires an approved runtime; no Fabric compatibility result is claimed. Local check tested separately in the PR handoff.
- **06.02 — Engine and language.** Apache Spark, [Spark SQL and DataFrames guide, 4.0.0](https://spark.apache.org/docs/4.0.0/sql-programming-guide.html), introductory engine/API discussion: SQL and DataFrame APIs can use the same Spark engine. Microsoft, [Lakehouse SQL analytics endpoint](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint), “What you can do” and “Access”: read-only table-data surface, separate from Spark writes. These establish capability, not performance superiority. Actual endpoint visibility and identities need live verification.

**Mechanism boundary:** A notebook contains inspectable cells and code; the compute engine executes code, and pipeline orchestration is separate. Tiny driver-loaded CSVs are intentionally not a distributed-ingestion example. This new evidence develops the existing briefs; no change to their intended outcome was needed.
