# The discovery factory

**Guide ID:** 12.04

**Status:** Draft outline

Trace deployed dependencies to their terminal sources and retain verifiable evidence.

Given a deployed model identifier and workspace, trace its actual bindings and transformations instead of assuming which customer tables it needs. Use a repeatable investigation to understand a deployed model before deciding what to build. The process may combine agents, scripts, metadata queries and deterministic extraction: inspect the model, trace upstream lineage to terminal sources, capture semantic and security contracts, record consumers and preserve evidence. Target-platform rationalization and ADO planning belong to the next process.

Run a read-only discovery procedure on one training model. Verify a sample of its lineage against deployed definitions and explicitly record an inaccessible upstream source.

Discovery establishes requirements; it does not create the implementation plan.

[Topic overview](../README.md) · [Supporting research](research.md)
