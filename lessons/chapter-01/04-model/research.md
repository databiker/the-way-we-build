# What does a language model generate from its input, who supplies it and what does the picker identify?

Checked 13 December 2026. Scope is the GitHub Copilot desktop app.

- **I** · [Google’s introduction to language models](https://developers.google.com/machine-learning/crash-course/llm/transformers) · Learned patterns and prediction in units of text.
- **G** · [Models in Copilot](https://docs.github.com/en/copilot/concepts/models/overview) · Named, automatic and Fusion selections.
- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **K** · [Managing context](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) · Available information for a response and the limits of retained conversation.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **H** · [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) · Access by plan and policy.
- **T** · [Local comparison](../evidence/README.md) · A controlled file lookup, independent of any model.

## Findings

Language models learn regularities during training. They generate output in small pieces using the supplied input. E shows how that output can include a request for a tool. K covers the current context. F distinguishes the model developer from the service providing access. G and H distinguish the picker from model availability.

## Cross-check and limits

Compare the same question without and then with the June line in T. The latter gives a specific source to cite, without guaranteeing a faithful answer. There was no controlled model inference. GitHub documents Auto and Fusion separately. Availability varies. A picker label alone cannot attribute a particular response.
