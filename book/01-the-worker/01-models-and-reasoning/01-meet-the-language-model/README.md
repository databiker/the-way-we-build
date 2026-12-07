# What is a large language model?

**Guide ID:** 01.01

**Status:** Illustrated draft

![Two-stage diagram: during training, text and code are used to adjust a neural network's parameters. The trained model then receives “The cat sat on the” and generates a possible continuation, “mat.”, token by token. Responses can be useful but wrong.](01.01-meet-the-language-model.png)

In the picture, a **large language model (LLM)** finishes “The cat sat on the” with “mat.” Why might it choose “mat”? During training, the model learned patterns from large amounts of text, including code. When it writes, it uses those patterns and the words so far to predict the next small piece of text, called a **token**. “Chair” would fit the sentence, too.

Now suppose you want to know where *your* cat sat. Both endings sound natural, but the opening words give the model no way to tell which is true. Give it the observation “I found paw prints on the chair,” and it has a reason to suggest the chair.

[How language models work](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work)

[Topic overview](../README.md) · [Supporting research](research.md)
