# Standardize the discovery output

**Status:** Draft outline

Define a structured, versioned output that the next process can consume.

### 12.05 · The discovery output contract

Two models refer to the same storage path using different table aliases; their discovery artifacts preserve the aliases and expose the same canonical source identity. Every model discovery should produce findings that can be compared across runs. A proposed versioned JSON schema includes model and workspace identity, capture time, semantic contract, lineage nodes and edges, canonical terminal sources, transformation rules, consumers, security, evidence references and unresolved findings. Human-readable summaries are derived from the structured evidence.

Validate two sample artifacts against a common schema. Join their terminal-source records by canonical identity; inspect the referenced evidence and ensure missing information is not represented as an empty requirement.

Make discovery evidence usable by the next engineer or process.

[Chapter overview](../README.md) · [Next section](../03-run-discovery-at-scale/manuscript.md)
