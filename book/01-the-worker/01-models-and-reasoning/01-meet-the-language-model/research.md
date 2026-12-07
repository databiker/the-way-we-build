# Research · What is a large language model?

[Guide 01.01](README.md)

## Research · Meet the model

**Verified:** 2026-12-05. Foundational example and current official VS Code documentation opened and read; no live Copilot comparison was conducted.

## 01.01 · Meet the language model

- **Training and response generation.** Finding: next-token prediction is a common generative-language-model training objective; additional training can support instruction following. Evidence: Meta, [The Llama 3 Herd of Models](https://arxiv.org/html/2407.21783v3#S2) (2024, arXiv v3), section 2 and Figure 1 distinguish pre-training and post-training; section 3 describes the training process. Microsoft, [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work), “How language models work” and “Tokens,” documents generation conditioned on learned patterns and supplied input, variable responses, and lack of automatic knowledge of a current codebase. Limit: Llama 3 is a concrete historical training example, not a description of every present-day architecture or training recipe. Do not equate a plausible response with project-specific evidence.
- **Teaching boundary.** The opening explains what an LLM is, how training and generation differ, and why plausible answers can be wrong. Context assembly belongs to 01.04–01.06 and actual tool execution to 01.07–01.08.

## 01.02 · Choose the right model

[Guide-specific findings](../08-choose-the-right-model/research.md)

## 01.03 · Giving the model time to think

[Guide-specific findings](../09-giving-the-model-time-to-think/research.md)

## Alignment

Revision 2026-12-06: the concept-first editorial pass retains 01.01–01.03 as short explanations of model capability, task-appropriate choice and reasoning effort. The original latch and refrigerator examples are historical teaching examples, not required content. The prior comparison research remains supporting evidence; no new performance claim or live run.

Operational concepts were rechecked against the opened Microsoft language-model and model-choice documentation on 2026-12-06. Use recommended effort rather than copying the reference image's medium-default wording as a universal product setting. Its model score bars are illustrations, not measured rankings. The supplied slide sheet is preserved as the design reference. The three SVGs recovered from the subsequent pilot are composition prototypes, not accepted final storybook illustrations.
