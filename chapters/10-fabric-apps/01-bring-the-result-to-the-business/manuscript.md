# Bring the result to the business

**Status:** Draft manuscript

The leader wants to choose February and West, see a clear answer and know when the request failed. Build a small storefront for that decision.

### 10.01 · What is a Fabric App?

Our app will show month and region selectors, eligible/lost counts and the governed Churn Rate. A **Fabric App** is a hosted application experience; it is separate from a Power BI app that packages reports. We use Microsoft's data app template and semantic-model connector, preserving the Chapter 8 definition. [Microsoft: semantic-model app path](https://learn.microsoft.com/en-us/fabric/apps/data-apps-template)

This chapter's starter is generated from the supported template rather than a separately maintained copy in the book. Before generation, the organizer confirms Fabric Apps availability, an approved Node/CLI environment, workspace creation rights, the Execute Queries tenant setting and the app users' model Build and Read permissions. Record exact versions and the workspace/model IDs; pin the generated lockfile. These app permissions differ from Chapter 9's data-agent path. [Microsoft: Copilot app setup prerequisites](https://learn.microsoft.com/en-us/fabric/apps/create-app-with-github-copilot)

In a new disposable folder, use the current guide's Rayfin dataapp creation command with your recorded training workspace. Add a fabric-semanticmodel connector named churnModel for the Chapter 8 model and install the exact version-matched packages printed by the tool. Inspect generated instructions and schema before asking the coding agent to change anything. No tenant credentials belong in source files.

If the template, connector or tenant feature is unavailable, stop the live path. Follow the on-page request/state example instead; it does not constitute a deployed app. This manuscript's app path has not been built or run.

### 10.02 · Frontend and backend

The storefront's visible counter is the **frontend**. It holds selections and displays results. Supporting services provide authentication and data access. Trace West/February: selection state, one DAX request through the generated delegated connector, governed measures, checked response, displayed values.

Ask the agent to locate these steps in the actual starter before editing. Keep the generated Fabric sign-in and connector access route. A local screenshot cannot show which user's model permissions governed the returned answer.

The counter does not invent a churn formula when the stockroom fails. It shows a usable error and keeps the selected period visible. Next we will read the request and result pieces closely enough to inspect that behavior.

[Chapter overview](../README.md) · [Next section](../02-build-the-application-pieces/manuscript.md)

