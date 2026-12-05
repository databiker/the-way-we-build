# Make the implementation reusable

**Status:** Draft outline

Separate utilities, configuration and parameters from repeated logic.

### 06.03 · What is a utility?

Instead of forging a new wrench for every repair, the engineer uses a reliable tool with a defined interface. A utility is reusable code for a common operation. Utilities centralize behavior that should be consistent across workloads, such as schema validation, logging or standardized transformations.

Find repeated logic in two training notebooks. Identify a narrow, reusable function and tests for its behavior.

Reuse where repetition is real; avoid abstractions without a purpose.

### 06.04 · What is a configuration file?

The same machine accepts a different settings sheet for each job, rather than being rebuilt for each batch. Configuration separates settings from executable logic. A configuration file supplies values such as source, target, mapping and mode. Secrets should be managed through approved credential systems, not committed configuration.

Inspect a nonsecret example configuration. Explain which fields control behavior and what validation prevents a bad setting.

Keep changing settings separate from reusable logic.

### 06.05 · What is parameterization?

One sorting machine handles different crates by changing its input settings. Parameters let one implementation handle different inputs. A parameterized notebook or workflow accepts explicit arguments, validates them and uses shared logic rather than duplicating a separate implementation for each dataset.

Run a training transformation against two small sample inputs using different parameters; check both expected outputs.

Prefer one well-defined implementation to unnecessary copies.

Make the comparison executable: extract the repeated operation into one small tested utility, feed it two source configurations and verify each result against supplied expected records. Reject a malformed configuration before writing. Decide whether a repeated batch replaces, appends or updates the intended records, explain the choice and retain that rule for pipeline validation. Keep credentials outside the example configuration.

[Chapter overview](../README.md) · [Next section](../03-coordinate-ingestion/manuscript.md)
