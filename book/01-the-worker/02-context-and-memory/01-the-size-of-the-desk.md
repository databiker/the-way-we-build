# What is a context window?

**Guide ID:** 01.04

**Status:** Draft manuscript

A model's **context window** limits how much information it can process in a request, measured in tokens. Instructions, the question, conversation history and retrieved file content can all occupy that space. The surrounding software assembles the context. [How context is assembled](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

A repository may contain thousands of files, but they are not automatically part of the model's context. An agent can retrieve the relevant files through available tools. The model also needs room to generate its response.

Think of a desk as a comparison for that finite working space: a larger desk can hold more material, but it is not the entire filing cabinet. A larger context window does not change the model's training.

**Available to retrieve and present in context are different states.**

[Topic overview](README.md) · [Supporting research](research/01.04-from-the-file-drawer-to-the-desk.md)
