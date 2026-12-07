# What is a token?

**Guide ID:** 01.14

**Status:** Illustrated draft

![A sleeping cat sits above the sentence “The cat naps.” Its three words become five tokens: “The”, “ cat”, “ n”, “aps” and “.”. Two highlighted pieces join to spell “naps”. A raised dot marks a space.](assets/01.14-what-is-a-token.png)

A **token** is a piece of text a language model reads or writes. Try counting the words in “The cat naps.” You get three. Now count the pieces on the right of the picture. You get five. The space before *naps* goes with the **n**, **aps** is another token, and the period gets one of its own. [How text becomes tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

Code breaks into pieces, too. In this example, `cat.sleep()` becomes three tokens: `cat`, `.sleep` and `()`. Both parentheses fit in one token. The tool that splits text this way is called a **tokenizer**. It gives each piece a number the model can use. Different models can split the same text in different places. [Examples of how text splits](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken)

**Why count tokens?** A model has room for only so many tokens at once. Your message, any instructions the app adds, and the answer all use some of that room. A long message can leave less room for the answer. The answer also has a limit of its own. [How model limits work](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

[Topic overview](README.md) · [Supporting research](research/01.14-what-is-a-token.md) · [Next guide](05-why-can-the-same-question-get-different-answers.md)

[Editable illustration source](assets/01.14-composition.json)
