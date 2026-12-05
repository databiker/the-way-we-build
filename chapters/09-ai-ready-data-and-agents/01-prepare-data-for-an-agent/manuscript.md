# Prepare data for an agent

**Status:** Draft manuscript

The leader would rather ask a question than learn the model diagram. The librarian needs a clear dictionary before interpreting the request.

### 09.01 · What makes data AI-ready?

Ask “How many customers did we lose?” Which month, which region and which definition of loss? Fluent language does not settle those choices. In this exercise **AI-ready** means a consumer can discover the intended meaning and we can check its answers; it is not a certification earned by adding descriptions.

Add descriptions to the Chapter 8 measures, including eligible customer-months, unknown exclusions, pooled totals and blank denominator behavior. Describe Month[month] as a calendar label and Customer[region] as the fixed fixture region. Hide confusing duplicate fields from intended analysis and retain only the necessary analytical surface. These are proposed engineering choices whose usefulness we will evaluate, not guarantees of answer quality.

Before enabling the agent, write down the February total and two region answers from the independent answers.csv. Hold that page outside the agent's generated result; it is our comparison standard.

### 09.02 · What is a Fabric data agent?

This worker answers analytical questions; the coding agent built the workshop. A **Fabric data agent** provides natural-language access to supported sources. Our source is the Chapter 8 published semantic model, so its analytical query must respect that model's meaning.

Have the organizer confirm supported paid capacity, enabled tenant AI settings, training item creation rights and the intended users. For this in-product data-agent path, Microsoft documents model Read permission as sufficient; do not import the app's Build permission requirement into this scenario. Modifying the model or Prep for AI requires its own author permissions. [Microsoft: create a data agent, prerequisites and model permissions](https://learn.microsoft.com/en-us/fabric/data-science/how-to-create-data-agent)

Create a named training data-agent item, add the recorded model as a source and verify workspace/model IDs. Use the semantic-model-supported guidance controls, including Prep for AI where enabled, rather than following SQL-source instructions or examples. Record exactly which controls your version supports. [Microsoft: source-specific configuration](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)

After the authoring smoke check, publish the named training agent and share it with the approved test users. Give the model-denied test user access to this same published agent while withholding model Read, so the denial tests the source boundary rather than inability to open the agent. Record the published agent version, model/guidance version and memberships; test users open that published item in separate signed-in sessions. Do not infer consumer results from the author's draft chat.

Ask “For February 2026, show Eligible Customers, Lost Customers and Churn Rate for all regions using the governed measures.” Expect 3,2,two-thirds. Inspect available source/query/result details for actual measures and filters. If details are hidden, record that verification limit; prose naming a measure does not prove it was called.

If capacity, source support, permissions or model visibility is missing, stop the live exercise and use the next section's constructed cases. This manuscript has not created or queried a tenant agent. Keep the difference between configured, inspected and demonstrated visible.

[Chapter overview](../README.md) · [Next section](../02-verify-the-answers/manuscript.md)

