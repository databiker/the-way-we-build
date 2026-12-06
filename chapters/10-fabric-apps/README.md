# Chapter 10 · Fabric Apps

**Status:** Draft outline

## Overview

The business leader needs a usable experience. Follow the same governed churn definitions into an application, introducing only the engineering concepts needed to build and test the experience.

**Learner's question:** How can the business leader explore the result?

**By the end:** Build and deploy a small Fabric App over the existing churn semantic model; verify known answers, filters, user access and loading, empty and error states.

## Sections

### [Bring the result to the business](01-bring-the-result-to-the-business/manuscript.md)

**Purpose:** Distinguish consumption experiences: reports, dashboards, visualization, filters, exploration, data agents and applications. Use the storefront picture to introduce Fabric Apps and the division between interface and data access.

**Outcome:** Trace a supported sample from the user's region selection through its semantic-model connection to the displayed governed measure.

**Scope and handoff:** Introduce the experience before examining the implementation building blocks.

### [Build the application pieces](02-build-the-application-pieces/manuscript.md)

**Purpose:** Build the application mental model: frontend, backend, APIs, JSON, GraphQL where applicable, JavaScript, TypeScript, components, state, requests and responses.

**Outcome:** Modify one filter and result component, inspect its types and data request, and handle a failing request without substituting invented data.

**Scope and handoff:** Teach the API used by this supported semantic-model path; contrast GraphQL only where relevant, without assuming it executes governed DAX measures. Keep custom service design outside this exercise.

### [Deliver the experience](03-deliver-the-experience/manuscript.md)

**Purpose:** Use the same governed churn definitions in the application work order.

**Outcome:** Deploy the app using the supported template and semantic-model connector; compare results with the model and test intended and restricted users in the deployed environment.

**Scope and handoff:** Do not introduce a second metric definition; the next chapter addresses the reusable workshop.

## Next chapter

**Bridge to [Chapter 11](../11-the-engineering-workshop/README.md).** What will the next engineer need on day one?

[Book index](../../README.md#read-the-book)
