# Chapter 2 · The Fabric world

**Status:** Draft manuscript

## Overview

The reader has completed a small local assignment with Copilot. Now a business leader wants to understand customer churn. Build a mental model of the storage beneath Fabric before following the customer data to a lakehouse and learning what a shortcut references.

**Learner's question:** Where does the customer data live?

**By the end:** Distinguish blob storage, a data lake, a data warehouse, a lakehouse and OneLake; trace a customer table to its source and explain what a lakehouse shortcut references.

## Sections

### [Enter the Fabric world](01-enter-the-fabric-world/manuscript.md)

**Purpose:** Locate the work in Fabric, then build the storage mental model in this order: blob storage, data lake, data warehouse, lakehouse, OneLake.

**Outcome:** Locate a workspace and distinguish the storage foundation, repository, analytical capabilities and Fabric's shared organizational lake.

**Scope and handoff:** Introduce one foundational concept at a time before examining Fabric lakehouse tables and shortcuts. Keep medallion layer responsibilities for Chapter 7.

### [Find the customer data](02-find-the-customer-data/manuscript.md)

**Purpose:** Explore lakehouses, tables and shortcuts without copying the source unnecessarily.

**Outcome:** Trace a customer table and its shortcut to the source it references.

**Scope and handoff:** Recognize the shortcut without creating it or resolving access; the next chapter handles identity and verification.

## Next chapter

**Bridge to [Chapter 3](../03-work-orders-and-identity/README.md).** Who can create that shortcut, and how do I prove it works?

[Book index](../../README.md#read-the-book)
