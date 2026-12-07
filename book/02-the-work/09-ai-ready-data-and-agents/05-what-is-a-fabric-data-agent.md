# What is a Fabric data agent?

**Guide ID:** 09.02

**Status:** Draft outline

A data agent lets people ask natural-language questions over supported data sources. The system interprets questions, selects appropriate data access mechanisms and returns a response; configuration, permissions and source quality affect results.

Create or configure the training data agent over the tested churn semantic model, check tenant/capacity prerequisites and the acting user's source permissions, and add guidance through the controls supported by that source type. Ask a known churn question and independently verify the source, governed measure, filters and result. The data agent is the worker answering analytical questions; distinguish it from the coding agent that helped build the model.

A fluent answer is not proof that the underlying query is correct.

Ground the setup in Microsoft's [creation guide](https://learn.microsoft.com/en-us/fabric/data-science/how-to-create-data-agent) and [source-specific configuration](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources). Do not transfer permission or instruction requirements from a different consumption path or source type. The exact training tenant setup and supported configuration remain to be verified during exercise development.

[Topic overview](README.md) · [Supporting research](research/09.01-prepare-data-for-an-agent.md)
