# What is context?

**Guide ID:** 01.04

**Status:** Illustrated draft

Cover the little flowered note on the right with your thumb. Where should everyone meet?

![A robot sees a question and a rain plan on a green desk. A dotted arrow brings a weather update from the filing cabinet. With all three notes, the robot can answer “In the library!”](01.04-context-window.png)

You can see rain through the window. Imagine the model receives only the words on the desk. With two notes, the best it can say is *“If it’s raining, meet in the library.”* Lift your thumb. Now it can say *“In the library!”*

**Context is the information the model receives for this reply.** Your question is part of it. The app can also include instructions, earlier messages and results from tools. Here, a tool looked up the weather. The update became part of the context when the app included it in the next request. [How an app assembles context](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

## Would a bigger desk help?

The **context window** is the desk’s capacity. It’s measured in [tokens](../../01-models-and-reasoning/04-what-is-a-token/README.md), the small units a model processes. The input and the reply share that space. Some models also use part of it for reasoning. [How the window fills up](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

There was plenty of room on this desk. What changed the answer was one short weather report.

Try covering the middle note instead. Now the model knows it’s raining, but who says the group meets in the library? Even a correct answer could be a lucky guess.

When an answer sounds too certain, ask **“Which line tells you where to go, and what tells you that rule applies today?”** Check both against the originals.

[Topic overview](../README.md) · [Supporting research](research.md)
