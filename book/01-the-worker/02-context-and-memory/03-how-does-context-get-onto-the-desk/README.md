# How is context assembled?

**Guide ID:** 01.21

**Status:** Illustrated draft

The message you type is one ingredient of the model's input. The **runtime**, the software running the agent, assembles that input for each model request. It combines instructions, your message, selected conversation history and supplied evidence. Files you reference, editor selections and tool results can also contribute, depending on the application and its settings. [Microsoft: how context is assembled](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

![Three source cards—Instructions, Your message and Selected history—flow into a runtime sorting stand. A read tool brings one excerpt from the available project records into the same stand. The runtime combines the material into an input folio sent to the model; archive and sales records stay on the shelf.](01.21-context-assembly.png)

Follow the blue arrows. The instruction says “Cite the source,” your message asks for the churn rule, and an earlier exchange clarifies that you mean monthly churn. Each contributes something different: how to answer, what to find and how to interpret the question. The sorting stand brings them together. Its **Select · combine · fit** label represents software choosing and packaging material within the finite context window; it is not a person reading on the model's behalf.

The shelf holds records the agent could read. Only `churn.md` follows the lower route through the **Read tool**, a program that returns file content. Its excerpt then appears inside the input folio: “30 days inactive.” That rule is invented for this example. The archive and sales records stay on the shelf. Their availability does not make their contents part of this request. Workspace search and file-reading tools can bring in relevant material, but do not guarantee that every relevant file is found. [Microsoft: workspace discovery](https://code.visualstudio.com/docs/agents/reference/workspace-context#search-and-read-tools)

The lower sentence adds time to the picture. A model request can produce a request to read a file rather than a final answer. The runtime runs that tool, receives its result and supplies it for a subsequent model request. The folio shows the input **after** the excerpt has arrived. The model did not read the file directly, and one user message can lead to several model requests as evidence arrives. [Microsoft: the agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

The drawing shows categories, not a universal message order. Runtimes differ in what they load automatically and how they package sources; history can be selected or summarized. In VS Code, an open file or suggested attachment does not always mean its complete contents were supplied. Reference an important source explicitly and inspect what the agent retrieved. [Microsoft: implicit and explicit context](https://code.visualstudio.com/docs/agents/concepts/context#implicit-context)

Choosing and maintaining the information used across these requests is part of **context engineering**. Some evidence can be supplied up front; other evidence can be fetched as the task develops. [Anthropic: context engineering and retrieval](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search)

When an answer misses a project decision, trace the route: which source held it, was that content returned or attached, and was it included in the relevant request? Being included still does not prove that a source is current or the answer is correct. The next guide asks which information the model actually needs.

**Available records enter context only when supplied.**

[Topic overview](../README.md) · [Supporting research](research.md)
