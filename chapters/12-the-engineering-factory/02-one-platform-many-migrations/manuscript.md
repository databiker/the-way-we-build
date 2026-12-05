# One platform, many migrations

**Status:** Draft outline

Distinguish shared implementation work from individual model discovery and release.

### 12.03 · One platform, many migrations

A churn model and a customer growth model need the same customer source. The second should not create a second shortcut merely because it is a different feature. A semantic model is a unit of discovery and release, but shared platform components are units of engineering work. A model-by-model migration should contribute to a common architecture. Treat reusable Bronze, Silver and Gold assets as shared capabilities with explicit contracts and downstream consumers.

Draw two model features over a shared source and transformation. Identify which work belongs to the platform and which is specific to each model.

Migrate models individually without building isolated implementations.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
