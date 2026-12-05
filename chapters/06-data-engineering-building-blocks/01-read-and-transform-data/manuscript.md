# Read and transform data

**Status:** Draft outline

Meet notebooks, Spark and SQL as tools for data engineering.

### 06.01 · What is a notebook?

An engineer's instruction book contains steps for reading raw materials, transforming them and writing a result. A notebook combines executable code with explanatory text and outputs. A Fabric notebook can run data-engineering logic using supported runtimes, such as Spark, and can be executed interactively or by orchestration.

Inspect an existing notebook. Identify its inputs, transformations, outputs, Markdown explanation and runtime dependencies.

A notebook performs the work; it is not the orchestration itself.

### 06.02 · Spark and SQL

A large processing machine handles distributed batches, while the ledger's query desk answers structured questions. Different execution engines can be appropriate for different work. Spark is a distributed processing engine; SQL is a language for querying and manipulating data through supported engines and endpoints.

Run a read-only sample query in a supported SQL endpoint and inspect equivalent logic in a Spark notebook. Compare intended use, not just syntax.

Choose an engine for the workload and its constraints.

Supply a tiny working customer-history example with readable inputs, output and expected rows. Have the reader predict a transformation, change one expression with the agent and compare the actual records with the prediction. Inspect a malformed value and distinguish a code error from a source-quality problem. Teach the small amount of code needed here rather than assume a programming background.

[Chapter overview](../README.md) · [Next section](../02-make-the-implementation-reusable/manuscript.md)
