# Research · Choose the right model

[Guide 01.02](README.md)

**Verified:** 2026-12-08. Current official pages opened and relevant sections read; pages report 2026-12-02. No live model comparison was conducted.

## Evidence

- **Task fit and trade-offs.** Microsoft, [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#choose-the-right-model), “Choose the right model,” “Context window,” “Thinking and reasoning,” and “AI credits and model costs.” Models differ in speed, reasoning, input capacity and cost. Fast responses can suit routine edits; reasoning capability can help multi-step investigations. A larger context window accommodates more material but does not fetch missing information or guarantee its effective use. Extra reasoning may increase time and usage without improving a simple answer. These are documented selection heuristics, not measured rankings across current models. No named model or numeric performance/rate claim is taught.
- **Fair comparison and decision.** Microsoft, [Compare and choose models for your coding tasks](https://code.visualstudio.com/docs/agents/guides/choose-a-model), “Choose an individual model,” “Prepare a small task,” “Review the results and choose,” and “Decide what to use next.” Keep the prompt, starting state, application/harness, instructions, tools and permissions fixed; compare a bounded task against independent requirements. Reject incorrect results, then consider review, repairs, follow-ups and reported usage. Missing usage is unknown, not zero. Repeat on representative work before generalizing; check missing context/setup before changing models. Adaptation here: a paper table and constructed sample answers require no repository or preview comparison feature. They teach evaluation, not measured model performance.
- **Access and controls.** Microsoft, [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models#change-the-model-for-chat), “Options for choosing a model,” “Change the model for chat,” “Organization-managed model defaults,” and “Configure thinking effort and context size.” Available individual models and defaults depend on account, harness and policy; the chat model picker selects an available model. Start with recommended settings. Automatic routing is distinct from an explicit fixed model: Auto chooses one per request, while Fusion can coordinate multiple models. The guide mentions the picker only as an optional orientation link, not a screenshot-based interface lesson. No exact account availability is promised.

## Teaching example and limits

The supplied synthetic rows are Ava/Active, Ben/Closed and Mia/Active. “Return names of Active customers only, in table order” has the independent expected answer Ava, Mia. Constructed answer A includes Ben and fails; constructed answer B passes. The letters denote illustrative candidates, with no assigned speed, price, architecture or actual model identity. This is an evaluation demonstration, not an experiment or an explanation of churn. It cannot establish which model is best at more demanding work.

The illustration and prose replace the old three-profile prototype's implied fixed ladder with task fit and a checkable choice. No directly affected neighbor requires revision: capabilities precede this guide; reasoning effort follows. The earlier research's proposed name exercise remains unobserved; no learner account, timing or cost results exist. Live use requires approved model access; the guide is complete as a paper explanation.

## Shared evidence

- [Meet the model](../01-meet-the-language-model/research.md)
- [Capabilities](../07-what-can-a-model-see-and-produce/research.md)
