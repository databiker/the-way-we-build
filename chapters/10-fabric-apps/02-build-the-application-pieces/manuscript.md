# Build the application pieces

**Status:** Draft outline

Meet APIs, GraphQL, TypeScript, components and state.

### 10.03 · APIs and GraphQL

A service counter has a menu of permitted requests. The customer asks for the exact information needed rather than the entire stockroom. An API defines how software requests or exchanges information. GraphQL defines a typed schema and lets clients request specified fields from it. Authentication, authorization and server behavior still govern access.

Trace the actual request used by the supported semantic-model connector and compare its returned measure with the model reference. Contrast that with a small GraphQL schema for app-owned records only if the example uses one: a GraphQL endpoint does not by itself evaluate the churn model's DAX measures. Do not build a parallel churn calculation to fit a convenient API.

An API is a contract, not an unrestricted doorway to the data.

### 10.04 · What is TypeScript?

The order form specifies which fields are dates, numbers or text so the engineer notices incompatible entries before processing. TypeScript adds a static type system to JavaScript. Types help developers describe expected data and function interfaces, catching many mistakes before execution. Runtime validation is still necessary at trust boundaries.

Inspect the type definition for a sample app response. Introduce a harmless incompatible field in a sandbox and check the type error.

Types improve correctness and maintainability; they do not validate every runtime value.

### 10.05 · Components and application state

Reusable signs, counters and displays form a storefront. The selected product and current order status determine what customers see. Reusable UI building blocks display and respond to changing information. Components compose the interface; state represents values that change, such as filters, selections, loading and errors. Keep state and data flow explicit.

Build or inspect a simple region selector and churn card. Verify loading, empty, success and error states with test data.

Design what users experience when things go wrong, not just the happy path.

Modify one supplied filter and result component with the coding agent, inspect the changed types and request, and run the starter's checks. Use labeled test responses for local loading/empty/error exercises, then separately verify the real connection; never hide a failed deployed request behind sample values.

[Chapter overview](../README.md) · [Next section](../03-deliver-the-experience/manuscript.md)
