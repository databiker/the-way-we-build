# What is a token?

**Guide ID:** 01.14

**Status:** Illustrated draft

![A sentence and a line of code are each split into tokens. “The cat naps.” becomes five tokens: “The”, “ cat”, “ n”, “aps” and “.”. The code cat.sleep() becomes three: “cat”, “.sleep” and “()”. A raised dot makes a space visible on the strips.](assets/01.14-what-is-a-token.png)

Read “The cat naps.” You see three words. A language model can receive that same sentence as five **tokens**. A token is one unit in the sequence the model reads or generates. A **tokenizer** turns the text into those units, each with its own number in the tokenizer’s vocabulary. [How text becomes tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

Look at *naps* in the picture. The space before it travels with the **n** on one slip. The remaining **aps** fills the next. Now look at the code. Its two parentheses share a slip. Read the slips back together, including the spaces, and you recover exactly what was typed. These splits come from one tokenizer. A different model can use a different vocabulary and split the same text another way. [Worked examples with different tokenizers](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken)

**Why count the pieces?** A model’s *context window* is the maximum number of tokens it can work with in one request. The text you supply and the tokens it generates must fit together. A longer passage can leave less room for the reply, which also has its own output limit. The model’s tokenizer can count the text you type. Leave room for instructions and message formatting the application adds, as well as for the answer. [Token counts and model limits](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

[Topic overview](README.md) · [Supporting research](research/01.14-what-is-a-token.md) · [Next guide](05-why-can-the-same-question-get-different-answers.md)

[Editable illustration source](assets/01.14-composition.json)
