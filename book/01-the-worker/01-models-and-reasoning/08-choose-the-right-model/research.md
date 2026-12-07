# Research · Choose the right model

[Guide 01.02](README.md)

**Verified:** 2026-12-05. Foundational example and current official VS Code documentation opened and read; no live Copilot comparison was conducted.

- **Choice and comparison.** Finding: choose according to the task, and compare correctness, time including corrections, and reported usage rather than a blanket model ranking. Evidence: Microsoft, [Compare and choose models for your coding tasks](https://code.visualstudio.com/docs/agents/guides/choose-a-model), “Choose an individual model,” “Prepare a small task,” and “Review the results and choose”; [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#choose-the-right-model), “Choose the right model” and “AI credits and model costs.” The guide recommends controlling prompt, starting state, instructions, tools and permissions; the manuscript adapts that method to a text-only beginner task rather than requiring the preview parallel-comparison feature or an existing repository. Limit: model rates, actual credit consumption, availability and behavior vary. Neither provider guidance nor this single exercise establishes a universal ranking; no comparative performance figure is asserted.
- **Current product behavior.** Evidence: Microsoft, [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models), “Options for choosing a model,” “Change the model for chat,” and “Organization-managed model defaults,” verified 2026-12-05. Explicit model selection is available in the chat model picker, subject to access and organizational policy. Auto may select a model per request, while Fusion may coordinate more than one; neither is a fixed individual model for a controlled comparison. No version-specific model names or rates are promised. The reader may first follow the exercise on paper and use the actual environment after 01.09's orientation.

## Shared evidence

- [Meet the model](../01-meet-the-language-model/research.md)
