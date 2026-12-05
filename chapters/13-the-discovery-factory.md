# Chapter 13 · The discovery factory

**Draft lesson outline.** The reader understands that many migrations can share platform assets. Begin with the deployed legacy semantic model and its upstream environment. A repeatable, read-only discovery process traces actual dependencies to terminal sources and produces a consistent evidence artifact for each model. Run it for one model or in bounded parallel batches. Keep target-platform rationalization and ADO planning out of this stage.

**Learner's question:** What does each deployed model actually require, and how can we find out at scale?

### 12.04 · The discovery factory

**Teaching point:** Use a repeatable investigation to understand a deployed model before deciding what to build.

**Definition:** The process may combine agents, scripts, metadata queries and deterministic extraction: inspect the model, trace upstream lineage to terminal sources, capture semantic and security contracts, record consumers and preserve evidence. Target-platform rationalization and ADO planning belong to the next process.

**Story example:** Give the engineer a model identifier and workspace. They trace its actual bindings and transformations instead of assuming which customer tables it needs.

**Practical check:** Run a read-only discovery procedure on one training model. Verify a sample of its lineage against deployed definitions and explicitly record an inaccessible upstream source.

**Takeaway:** Discovery establishes requirements; it does not create the implementation plan.

### 12.05 · The discovery output contract

**Teaching point:** Every model discovery should produce findings that can be compared across runs.

**Definition:** A proposed versioned JSON schema includes model and workspace identity, capture time, semantic contract, lineage nodes and edges, canonical terminal sources, transformation rules, consumers, security, evidence references and unresolved findings. Human-readable summaries are derived from the structured evidence.

**Story example:** Two models refer to the same storage path using different table aliases; their discovery artifacts preserve the aliases and expose the same canonical source identity.

**Practical check:** Validate two sample artifacts against a common schema. Join their terminal-source records by canonical identity; inspect the referenced evidence and ensure missing information is not represented as an empty requirement.

**Takeaway:** Make discovery evidence usable by the next engineer or process.

### 12.06 · Discover broadly, deliver incrementally

**Teaching point:** Discovery can run across the estate without requiring simultaneous implementation.

**Definition:** Independent model investigations can run in bounded parallel batches using the same procedure and schema. Capture per-run status and evidence, retry failures selectively, and aggregate only validated findings; do not gate all delivery on every discovery finishing.

**Story example:** A handful of engineers run discovery across a portfolio of 25 illustrative models. Shared sources appear in the aggregated findings while ready migrations continue.

**Practical check:** Run the same procedure on three sample models in parallel or in a simulated batch. Compare schema validity and shared requirements, and retain a failed discovery as an explicit exception.

**Takeaway:** Scale discovery independently of implementation capacity.

**Bridge to [Chapter 14](14-the-planning-factory.md).** Given the discovered requirements and the current platform, what work is actually needed and in what order?
