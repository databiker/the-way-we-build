# Chapter 6 · Data engineering building blocks

**Draft lesson outline.** The customer data is accessible. Introduce the basic building blocks used to ingest and transform data, then show how a repeatable pattern can serve more than one source.

**Learner's question:** How do I bring in the next table?

### 06.01 · What is a notebook?

**Teaching point:** A notebook combines executable code with explanatory text and outputs.

**Definition:** A Fabric notebook can run data-engineering logic using supported runtimes, such as Spark, and can be executed interactively or by orchestration.

**Story example:** An engineer's instruction book contains steps for reading raw materials, transforming them and writing a result.

**Practical check:** Inspect an existing notebook. Identify its inputs, transformations, outputs, Markdown explanation and runtime dependencies.

**Takeaway:** A notebook performs the work; it is not the orchestration itself.

### 06.02 · Spark and SQL

**Teaching point:** Different execution engines can be appropriate for different work.

**Definition:** Spark is a distributed processing engine; SQL is a language for querying and manipulating data through supported engines and endpoints.

**Story example:** A large processing machine handles distributed batches, while the ledger's query desk answers structured questions.

**Practical check:** Run a read-only sample query in a supported SQL endpoint and inspect equivalent logic in a Spark notebook. Compare intended use, not just syntax.

**Takeaway:** Choose an engine for the workload and its constraints.

### 06.03 · What is a utility?

**Teaching point:** A utility is reusable code for a common operation.

**Definition:** Utilities centralize behavior that should be consistent across workloads, such as schema validation, logging or standardized transformations.

**Story example:** Instead of forging a new wrench for every repair, the engineer uses a reliable tool with a defined interface.

**Practical check:** Find repeated logic in two training notebooks. Identify a narrow, reusable function and tests for its behavior.

**Takeaway:** Reuse where repetition is real; avoid abstractions without a purpose.

### 06.04 · What is a configuration file?

**Teaching point:** Configuration separates settings from executable logic.

**Definition:** A configuration file supplies values such as source, target, mapping and mode. Secrets should be managed through approved credential systems, not committed configuration.

**Story example:** The same machine accepts a different settings sheet for each job, rather than being rebuilt for each batch.

**Practical check:** Inspect a nonsecret example configuration. Explain which fields control behavior and what validation prevents a bad setting.

**Takeaway:** Keep changing settings separate from reusable logic.

### 06.05 · What is parameterization?

**Teaching point:** Parameters let one implementation handle different inputs.

**Definition:** A parameterized notebook or workflow accepts explicit arguments, validates them and uses shared logic rather than duplicating a separate implementation for each dataset.

**Story example:** One sorting machine handles different crates by changing its input settings.

**Practical check:** Run a training transformation against two small sample inputs using different parameters; check both expected outputs.

**Takeaway:** Prefer one well-defined implementation to unnecessary copies.

### 06.06 · What is a data pipeline?

**Teaching point:** A pipeline coordinates data activities and dependencies.

**Definition:** A Fabric Data Factory pipeline can orchestrate tasks such as copying data, running notebooks and conditional activities, with triggers and monitoring as supported.

**Story example:** A dispatcher tells the receiving crew when to work, waits for completion and sends the next job to the processing crew.

**Practical check:** Inspect a training pipeline run. Identify inputs, dependencies, success and failure paths, and the evidence of completion.

**Takeaway:** The pipeline coordinates work; individual activities perform it.

### 06.07 · Work order 02: Ingest a table

**Teaching point:** Establish a reproducible path from a source to a target table.

**Definition:** Use an existing ingestion pattern where applicable; choose the supported access method, define settings and add only missing logic.

**Story example:** Receive a new batch of customer records and preserve it in the appropriate storage area.

**Practical check:** Acceptance: expected schema and row-level checks pass, reruns behave as specified, failures are visible, and the execution is documented.

**Takeaway:** A one-time successful run is not yet a dependable process.

**Bridge to [Chapter 7](07-medallion-architecture-and-products.md).** How do raw records become a churn data product?
