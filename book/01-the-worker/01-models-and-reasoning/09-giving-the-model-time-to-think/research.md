# Research · Giving the model time to think

[Guide 01.03](README.md)

**Verified:** 2026-12-05. Foundational example and current official VS Code documentation opened and read; no live Copilot comparison was conducted.

- **Reasoning effort and limits.** Finding: extra inference computation can help on complex tasks but does not guarantee quality; it can increase time and usage. Settings and defaults are model-dependent, and adaptive thinking need not spend a fixed token budget. Evidence: Microsoft, [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#thinking-and-reasoning), “Thinking and reasoning” and “Thinking effort”; [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models#configure-thinking-effort-and-context-size), “Configure thinking effort and context size,” verified 2026-12-05. Provider corroboration: OpenAI, [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning#reasoning-effort), “Reasoning effort,” verified 2026-12-05, documents model-dependent supported levels and adaptive reasoning. This is provider documentation of the controls, not an independent empirical performance claim across models. No fixed time, compute multiplier, or improvement rate is asserted. The door analogy represents working through alternative explanations, not literally thinking like a person.
- **Open question — 01.02–01.03.** The two proposed comparisons have not been run in a live learner environment. Model access and available effort settings are not established for the target training account; response correctness, timing and AI credit usage remain unobserved. The name task has a checkable expected output by construction; the door task has qualitative checks, not a uniquely correct diagnosis. Repeat comparisons with a fixed starting state if actual results are later included. Do not present filled-in results without evidence. The restored 01.09 introduces Copilot; 01.10 supplies the small repair and optional configuration comparison. The earlier model/door experiment designs remain unobserved supporting background.

## Shared evidence

- [Meet the model](../01-meet-the-language-model/research.md)
