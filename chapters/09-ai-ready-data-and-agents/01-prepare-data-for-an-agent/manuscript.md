# Prepare data for an agent

**Status:** Draft outline

Understand what makes data AI-ready and how a Fabric data agent uses it.

### 09.01 · What makes data AI-ready?

A librarian performs better when the reference books are organized, terminology is clear and correct examples are available. AI-ready data has meaning, relevance and verifiable behavior. Clear names, definitions, relationships and approved examples guide AI consumers. Focused metadata and instructions can reduce ambiguity without replacing evaluation.

Prepare a small semantic model for representative AI questions. Identify ambiguous terms, unnecessary fields and trusted example answers.

Context engineering applies to data consumption too.

### 09.02 · What is a Fabric data agent?

A librarian translates a business question into a search of the relevant ledgers and explains the answer. A data agent lets people ask natural-language questions over supported data sources. The system interprets questions, selects appropriate data access mechanisms and returns a response; configuration, permissions and source quality affect results.

Create or configure the training data agent over the tested churn semantic model, check tenant/capacity prerequisites and the acting user's source permissions, and add guidance through the controls supported by that source type. Ask a known churn question and independently verify the source, governed measure, filters and result. The data agent is the worker answering analytical questions; distinguish it from the coding agent that helped build the model.

A fluent answer is not proof that the underlying query is correct.

Ground the setup in Microsoft's [creation guide](https://learn.microsoft.com/en-us/fabric/data-science/how-to-create-data-agent) and [source-specific configuration](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources). Do not transfer permission or instruction requirements from a different consumption path or source type. The exact training tenant setup and supported configuration remain to be verified during exercise development.

[Chapter overview](../README.md) · [Next section](../02-verify-the-answers/manuscript.md)
