# Research · What is a utility?

[Guide 06.03](README.md)

## Research · Make the implementation reusable

Verified 2026-12-05. Shared utility, strict allowlists, fixtures, expected CSVs and snapshot ownership are proposed teaching code and design, not Microsoft product requirements.

- **06.03–06.04 — Shared behavior and validated settings.** Inspect [ingestion.py](../practice/02-make-the-implementation-reusable/ingestion.py), `load_config`, `prepare` and `reconcile`, against the supplied inputs and manually authored expected records. The narrow extraction exercise retains both runs' behavior. Local verification covers callbacks and SQLite only; this code's use of driver lists limits it to tiny fixtures. Configuration naming does not establish authorization.
- **06.05 — Notebook parameter passing.** Microsoft, [Develop, execute, and manage notebooks](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook#designate-a-parameters-cell), “Designate a parameters cell” and “Assign parameters values from a pipeline”: marked cell supplies defaults; pipeline supplies overrides; supported simple types include String and Boolean. Candidate uses explicit scalar names and requires UI confirmation after import. No assertion that a tag alone proves Fabric setup.
- **06.05 — Replace versus append.** Apache Spark, [DataFrameWriter.mode, version 4.0.0](https://spark.apache.org/docs/4.0.0/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrameWriter.mode.html), mode definitions: overwrite replaces existing data; append adds rows. The sample's repeatable-result claim is conditional on fixed input/code/configuration, one writer and exclusive full-snapshot targets. It does not establish multi-table atomicity, concurrency handling or production recovery. Run the supplied tests and then the actual Fabric notebook before claiming either environment's behavior.

**Analogy boundary:** A wrench represents a defined reusable function; a settings sheet represents values, not credentials or granted access. The notebook's parameter chooses the validated sheet. No global factory or source-system abstraction is introduced. Chapter 7 still owns business deduplication and missing-key treatment.
