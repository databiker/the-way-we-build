# What is a context window?

**Guide ID:** 01.04

**Status:** Illustrated draft

An agent may have access to a whole project while its model receives only a few pieces of it in a particular request. The model's **context window** is the limit on how much information that request can hold, measured in [tokens](../../01-models-and-reasoning/04-what-is-a-token/README.md). Instructions, your question, selected conversation history and supplied file content share that finite capacity. The software running the agent assembles those inputs. [Microsoft: context and its limits](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction)

![A filing cabinet of available project files sits outside a finite desk representing one model request. Software assembles input onto the desk: instructions, the question, selected history and a file excerpt. A token-capacity bracket spans those inputs and room for the response.](01.04-context-window.png)

Look at the cabinet and the desk separately. The cabinet contains project files that could be retrieved. The desk represents information supplied for **one model request**. In this hypothetical project, a saved churn rule says “30 days inactive.” The file excerpt on the desk makes that project decision available to the model for this request. Merely storing the rule in the cabinet would not include it. Available tools can help an agent find and read a file; their results can then enter a later request. The entire repository is not automatically sent to the model. [Microsoft: how context is assembled](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

The empty area matters too: generation needs room. For example, OpenAI's API counts input, generated output and, for reasoning models, reasoning tokens toward context capacity. An advertised window is therefore not all available for pasted documents. Exact limits and accounting depend on the model and software; the drawing shows no fixed allocation. [OpenAI: managing the context window](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

A larger window allows more material in a request. It does not change the model's training, and the desk comparison does not promise that every included detail will be used correctly. Context supplies information for the current work; it is not a permanent update to the model. [Microsoft: context, knowledge and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory)

If the model cannot state your project's churn rule, ask which source was actually included before assuming that access to the repository supplied the answer. The next guides explain the messages that make up a request and how the software brings them together.

**Available to retrieve and present in context are different states.**

[Topic overview](../README.md) · [Supporting research](research.md)
