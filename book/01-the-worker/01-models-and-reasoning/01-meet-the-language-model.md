# What is a large language model?

**Guide ID:** 01.01

**Status:** Illustrated draft

![Two-stage diagram: during training, text and code are used to adjust a neural network's parameters. The trained model then receives “The cat sat on the” and generates a possible continuation, “mat.”, token by token. Responses can be useful but wrong.](assets/01.01-meet-the-language-model.png)

A **large language model (LLM)** is software trained on large collections of data, including text and computer code. At its core is a neural network: a mathematical system with many adjustable numerical values, called parameters. During training, those values are adjusted to learn patterns and relationships in language.

Given a prompt, a generative language model predicts the next small piece of text, called a token, and uses the text so far to repeat the process. For example, given “The cat sat on the”, it might continue with “mat” or “chair”. At a much larger scale, this capability lets it explain ideas, summarize material and write code. A plausible response can still be incorrect; the model does not automatically have access to current project information.

**An LLM generates responses from learned patterns and the information supplied to it.**

[How language models work](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work)

[Topic overview](README.md) · [Supporting research](research/01.01-meet-the-model.md)
