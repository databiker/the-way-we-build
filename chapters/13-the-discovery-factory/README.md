# Chapter 13 · The discovery factory

**Status:** Draft manuscript

## Overview

The reader understands that many migrations can share platform assets. Begin with the deployed legacy semantic model and its upstream environment. A repeatable, read-only discovery process traces actual dependencies to terminal sources and produces a consistent evidence artifact for each model. Run it for one model or in bounded parallel batches. Keep target-platform rationalization and ADO planning out of this stage.

**Learner's question:** What does each deployed model actually require, and how can we find out at scale?

**By the end:** Run read-only discovery on the legacy training model, validate its evidence artifact and compare a bounded batch containing a second model and a failed investigation.

## Sections

### [Discover what the model requires](01-discover-what-the-model-requires/manuscript.md)

**Purpose:** Trace deployed dependencies to their terminal sources and retain verifiable evidence.

**Outcome:** Trace a deployed semantic model's actual upstream dependencies to terminal sources and retain evidence for the trace.

**Scope and handoff:** Keep investigation read-only; defer target-state reconciliation and implementation planning to Chapter 14.

### [Standardize the discovery output](02-standardize-the-discovery-output/manuscript.md)

**Purpose:** Define a structured, versioned output that the next process can consume.

**Outcome:** Produce and validate the versioned artifact; verify a lineage edge against deployed definitions and preserve inaccessible sources as explicit unknowns.

**Scope and handoff:** Standardize the output contract before coordinating multiple investigations.

### [Run discovery at scale](03-run-discovery-at-scale/manuscript.md)

**Purpose:** Run independent investigations in parallel without requiring simultaneous implementation.

**Outcome:** Run a small bounded batch or labeled simulation, reconcile shared source identities and retain per-run failures without turning unknowns into empty requirements.

**Scope and handoff:** Do not equate parallel discovery with parallel implementation; the Planning Factory reconciles their shared requirements.

## Next chapter

**Bridge to [Chapter 14](../14-the-planning-factory/README.md).** Given the discovered requirements and the current platform, what work is actually needed and in what order?

[Book index](../../README.md#read-the-book)

