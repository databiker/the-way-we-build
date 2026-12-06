# Fabric Apps

Bring the governed result to the business through an application; introduce the frontend, backend, APIs, GraphQL, TypeScript, components and state.

## Guides

- [10.01 · What is a Fabric App?](10.01-what-is-a-fabric-app.md)
- [10.02 · Frontend and backend](10.02-frontend-and-backend.md)
- [10.03 · APIs and GraphQL](10.03-apis-and-graphql.md)
- [10.04 · What is TypeScript?](10.04-what-is-typescript.md)
- [10.05 · Components and application state](10.05-components-and-application-state.md)
- [10.06 · Work order 07: Build an experience](10.06-work-order-07-build-an-experience.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **10.01, 10.02:** Distinguish consumption experiences: reports, dashboards, visualization, filters, exploration, data agents and applications. Use the storefront picture to introduce Fabric Apps and the division between interface and data access. Trace a supported sample from the user's region selection through its semantic-model connection to the displayed governed measure. Introduce the experience before examining the implementation building blocks.
- **10.03, 10.04, 10.05:** Build the application mental model: frontend, backend, APIs, JSON, GraphQL where applicable, JavaScript, TypeScript, components, state, requests and responses. Modify one filter and result component, inspect its types and data request, and handle a failing request without substituting invented data. Teach the API used by this supported semantic-model path; contrast GraphQL only where relevant, without assuming it executes governed DAX measures. Keep custom service design outside this exercise.
- **10.06:** Use the same governed churn definitions in the application work order. Deploy the app using the supported template and semantic-model connector; compare results with the model and test intended and restricted users in the deployed environment. Do not introduce a second metric definition; the Workshop addresses the reusable engineering environment.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
