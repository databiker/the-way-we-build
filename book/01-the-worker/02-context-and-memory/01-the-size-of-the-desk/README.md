# What is context?

**Guide ID:** 01.04

**Status:** Draft manuscript

Imagine asking someone to "make it lighter." Are you talking about a heavy bag, a dark paint color, or a dim lamp? The words are the same. What surrounds them changes their meaning.

For a language model, **context is the information supplied for the current model request**. It gives the model the material it can use to interpret a question and decide what to say or do next. Your message is one piece; the rest may include instructions, selected conversation history, images, file excerpts and tool results. The agent's harness (the software coordinating the model and its tools) assembles that information. [Microsoft: understand context in AI agents](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

## The worker, the desk and the cabinet

Our clockwork brain represents the model and the general capabilities it acquired during training. The green desk represents one request: the notes and pages on it are the current context. The filing cabinet represents information the agent could retrieve, but which is not necessarily on the desk.

- **Training:** the model can already explain how a lamp works. That does not tell it which lamp you own.
- **Context:** a photograph of your lamp, your request and an instruction to avoid guessing can give the model the information it needs to discuss your particular lamp.
- **Available knowledge:** the lamp's manual might be saved in a file. Until relevant content is supplied to the model, it is not part of this request.

These are different things. Giving the model a manual to work with does not retrain it. And connecting an agent to a folder does not automatically put all its contents into context. [Microsoft: context, knowledge, and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory)

## Context changes as work happens

The agent may ask a tool to find the manual. When the harness returns the relevant pages to the model in a later request, they become part of that request's context. A single conversation can involve many such requests; earlier messages may be selected or summarized rather than included in full. The model can use the new information without having changed its trained parameters. [OpenAI: conversation state](https://developers.openai.com/api/docs/guides/conversation-state#manually-manage-conversation-state) · [Microsoft: context assembly](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

The desk has an edge. That is the **context window**: the model's finite capacity, measured in [tokens](../../01-models-and-reasoning/04-what-is-a-token/README.md). Context is what is supplied; the window is how much can fit. Generation needs room too: for example, OpenAI's API counts input, output and reasoning tokens toward this limit. Exact accounting depends on the model and runtime. [OpenAI: managing the context window](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

> **Previous illustration, retained for comparison:** the original context-window page depicts a different example. It is not the new artwork for #288.

![Previous illustration of the bounded desk, including the current input and space for generation; available files remain outside the request.](01.04-context-window.png)

More space can accommodate more material, but information being included does not guarantee the model will interpret it correctly. A saved preference or earlier discussion can inform later work if it is brought into the relevant request; it is not the same as the model having a permanent memory of everything you said.

When an agent gives an answer that misses the point, consider the desk before blaming the brain: did it receive the goal, the relevant facts and the constraints that make this situation different? Sometimes the missing piece is not a better model or more reasoning. It is the right information.

**The prompt is what you ask. Context is what the model has to work with. The context window is the limit on how much can fit.**

[Topic overview](../README.md) · [Supporting research](research.md)
