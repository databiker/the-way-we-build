# Chapter 3 · The first work order and identity

**Status:** Draft manuscript

## Overview

The reader can identify a shortcut and its target. The first formal work order makes the customer source available in the training lakehouse through an approved identity, with evidence that the intended access works.

**Learner's question:** Who can create that shortcut, and how do I prove it works?

**By the end:** Complete a bounded shortcut work order; verify its target, allowed read and denied-access boundary using the identities intended for those operations.

## Sections

### [Start with a work order](01-start-with-a-work-order/manuscript.md)

**Purpose:** Define the desired result and distinguish identity, authentication and authorization.

**Outcome:** State the desired result and evidence for the shortcut assignment; distinguish identity, authentication and authorization.

**Scope and handoff:** Establish the work order before comparing concrete identity types.

### [Choose the right identity](02-choose-the-right-identity/manuscript.md)

**Purpose:** Compare user accounts, service principals and managed identities.

**Outcome:** Explain which identity is appropriate for the assignment and why its access must be verified.

**Scope and handoff:** Compare identities here; execute and validate the shortcut in the next section.

### [Create and verify a shortcut](03-create-and-verify-a-shortcut/manuscript.md)

**Purpose:** Complete the first formal work order using the intended identity.

**Outcome:** Complete and inspect the shortcut change, test target and read behavior, and distinguish an expected denial from a broken shortcut.

**Scope and handoff:** Use a disposable training target and record separate create/read identity evidence; stop for unsupported or missing access. Git history and shared work tracking follow in Chapter 4.

## Next chapter

**Bridge to [Chapter 4](../04-git-and-azure-devops/README.md).** How can a teammate see what I changed?

[Book index](../../README.md#read-the-book)

