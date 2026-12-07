# What is a large language model?

**Guide ID:** 01.01

**Status:** Illustrated draft

![Two-stage diagram: during training, text and code are used to adjust a neural network's parameters. The trained model then receives “The cat sat on the” and generates a possible continuation, “mat.”, token by token. Responses can be useful but wrong.](01.01-meet-the-language-model.png)

A **large language model (LLM)** is software trained on large amounts of text and code to generate language. During training, it adjusts the numbers inside its neural network, called **parameters**, as it learns patterns in how words and phrases fit together.

When you give the model a prompt, it uses those patterns and the text so far to predict the next small piece of text, called a **token**. In the illustration, “The cat sat on the” might continue with “mat” or “chair.” The model repeats that step to build a response, whether it’s finishing a sentence, summarizing a report, or writing code. An answer can sound convincing and still be wrong.

[How language models work](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work)

[Topic overview](../README.md) · [Supporting research](research.md)
