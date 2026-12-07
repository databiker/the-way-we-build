# Research · Work order 07: Build an experience

[Guide 10.06](README.md)

## Research · Deliver the experience

Verified against opened Microsoft Learn documentation on 2026-12-05. These are documented capabilities, not an executed training exercise.

- **10.06 — Reuse the semantic model.** Microsoft's [Create an app connected to a semantic model](https://learn.microsoft.com/en-us/fabric/apps/data-apps-template), “Create the app,” “Add the semantic model connector,” and “Deploy and verify the app,” documents a data app starter and delegated semantic-model connector. This supports keeping the semantic models topic’s measure authoritative. Its GraphQL features do not justify replacing that measure with a second calculation. The plan now requires this connection rather than an unspecified data interface.
- **10.06 — Prerequisites and distinct checks.** Microsoft's [Create a semantic model app with GitHub Copilot](https://learn.microsoft.com/en-us/fabric/apps/create-app-with-github-copilot), “Prerequisites,” requires enabled tenant features and appropriate workspace and model permissions. The template guide's “Browser validation” and “Deploy and verify the app” distinguish frontend checks from checking the deployed model connection. Plan both; a local screen is insufficient.
- **Open exercise question — 10.06.** Confirm feature availability, current template/CLI versions, delegated access and denied-user behavior in the teaching tenant. Build, browser and deployment checks have not run. Revalidate these changing prerequisites before declaring operational instructions tenant-tested. Do not silently substitute mock data or a different product when the connection is unavailable.

## Shared evidence

- [Application delivery and operations](../research.md)
