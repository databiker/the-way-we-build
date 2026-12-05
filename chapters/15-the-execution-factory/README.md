# Chapter 15 · The execution factory

**Status:** Draft manuscript

## Overview

The reader has a dependency-aware plan rather than an isolated backlog. Pick up approved work whose prerequisites are satisfied, use the shared workshop to implement and review it, and verify its behavior in the intended environment. Update the work record and platform state so that subsequent execution and planning can rely on current evidence.

**Learner's question:** How can engineers and agents repeatedly deliver eligible work and demonstrate that it is done?

**By the end:** Deliver an eligible shared change through review and training deployment; recover a failed release, verify parity and intended access, then update evidence and dependent readiness.

## Sections

### [Pick up ready work](01-pick-up-ready-work/manuscript.md)

**Purpose:** Execute an approved work order using the shared workshop and current prerequisite status.

**Outcome:** Claim an approved ready item, recheck current prerequisites and use a fresh agent in an isolated branch to implement only that outcome.

**Scope and handoff:** Keep implementation scoped to ready work; delivery review and coordination follow.

### [Review and coordinate delivery](02-review-and-coordinate-delivery/manuscript.md)

**Purpose:** Apply proportionate review, quality gates and repeatable orchestration.

**Outcome:** Run change review and appropriate checks; test conflicting claims, blocked work and a failed validation without allowing them to bypass the release gate.

**Scope and handoff:** Do not treat orchestration or a merged change as proof of deployed behavior.

### [Close the loop](03-close-the-loop/manuscript.md)

**Purpose:** Verify production behavior and update the work records that inform later planning.

**Outcome:** Verify runtime identity, product contract and model parity after deployment; exercise recovery, record operational ownership and reevaluate downstream work only on current evidence.

**Scope and handoff:** Close the migration with release evidence, freshness and failure signals, an owner and a recovery note. Test the operational handoff; systematic codebase improvement follows in Chapter 16.

## Next chapter

**Bridge to [Chapter 16](../16-the-optimization-factory/README.md).** How do we systematically improve the existing codebase and architecture over time?

[Book index](../../README.md#read-the-book)

