# How does a model learn?

**Guide ID:** 01.12

**Status:** Reviewed

![A four-step training loop: the prefix “The cat sat on the” is used to predict next tokens; the actual token “mat” has an illustrative probability of 20%, giving a loss of about 1.61. Example numerical weights are adjusted, and a return arrow repeats the process across many examples.](assets/01.12-how-does-a-model-learn.png)

During **pretraining**, a generative language model learns from examples of text and code. Take a sentence: “The cat sat on the mat.” The model sees the beginning and estimates the likelihood of possible next tokens, such as “mat” or “chair.”

The training program compares those probabilities with the token that actually came next in the example. The **loss** measures how poorly the model predicted it—even a correct top guess can have a high loss if the model gave it low probability. An optimization algorithm adjusts the model's numerical parameters (also called weights) to reduce loss across many examples. Repeat this process on vast amounts of data, and patterns of language, code and relationships become encoded in the parameters. The drawing simplifies the process: the illustrated 20% probability gives a loss of about 1.61 for that token. The probabilities and weight changes are examples, not measured values from a trained model.

[How next-token training works](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html#training-predict-the-next-token-everywhere) · [How neural network weights are updated](https://developers.google.com/machine-learning/crash-course/neural-networks/backpropagation)

Further training can shape behavior such as following instructions. A trained model is not a searchable library of its training documents, although it can sometimes reproduce memorized passages. When you ask about today's approved customer churn definition, the model may need the actual project document; providing it for a response does not by itself retrain the model.

[Using a trained model without changing its weights](https://openai.com/index/language-models-are-few-shot-learners/) · [Evidence of training-data memorization](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting)

**Training changes the model's parameters. Answering normally uses them without changing them.**

[Topic overview](README.md) · [Supporting research](research/01.12-how-does-a-model-learn.md) · [Next: What happens when a model answers?](03-what-happens-when-a-model-answers.md)
