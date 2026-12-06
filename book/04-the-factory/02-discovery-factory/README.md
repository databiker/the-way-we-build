# The discovery factory

Find and record the deployed models’ requirements; standardize outputs and run discovery independently at scale.

## Guides

- [12.04 · The discovery factory](12.04-the-discovery-factory.md)
- [12.25 · How do we follow a model dependency?](12.25-how-do-we-follow-a-model-dependency.md)
- [12.26 · How do we identify the same source twice?](12.26-how-do-we-identify-the-same-source-twice.md)
- [12.27 · What should discovery do when evidence is missing?](12.27-what-should-discovery-do-when-evidence-is-missing.md)
- [12.05 · The discovery output contract](12.05-the-discovery-output-contract.md)
- [12.28 · How do we verify a discovery artifact?](12.28-how-do-we-verify-a-discovery-artifact.md)
- [12.06 · Discover broadly, deliver incrementally](12.06-discover-broadly-deliver-incrementally.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **12.04:** Trace deployed dependencies to their terminal sources and retain verifiable evidence. Trace a deployed semantic model's actual upstream dependencies to terminal sources and retain evidence for the trace. Keep investigation read-only; defer target-state reconciliation and implementation planning to the planning factory.
- **12.05:** Define a structured, versioned output that the next process can consume. Produce and validate the versioned artifact; verify a lineage edge against deployed definitions and preserve inaccessible sources as explicit unknowns. Standardize the output contract before coordinating multiple investigations.
- **12.06:** Run independent investigations in parallel without requiring simultaneous implementation. Run a small bounded batch or labeled simulation, reconcile shared source identities and retain per-run failures without turning unknowns into empty requirements. Do not equate parallel discovery with parallel implementation; the Planning Factory reconciles their shared requirements.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
