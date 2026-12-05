# Watch the agent work

**Status:** Draft outline

See how tools and the reason–act–observe loop turn a model into an agent.

### 01.07 · Giving the model tools

Recall how the engineer followed the refrigerator drawing index to its current revision in 01.05–01.06. Connect that search-and-read action to the opening question, “Where does our team keep its tests?” Show the agent searching the practice project and reading one existing test. Pause so the reader can open the file and check what the agent found. Then show how an edit tool can add a test and a command can run it. The model requests each action and the software around it invokes the permitted tool. [Tools available in VS Code](https://code.visualstudio.com/docs/agents/reference/tools-reference)

The harness can expose file operations, terminal commands, search and external APIs. Observe which tools are available and which actions need approval. Capability and permission are different things.

### 01.08 · From model to agent

Follow one test through the loop. The agent reads the function, adds a test and runs it. Pause at the output. If the test fails, what should the agent inspect next? If it passes, what should the learner check before accepting the edit? The reader traces how a result changes the next action and learns to ask for two pieces of evidence, the changed file and the test output.

The runtime supports a reason, act, observe and adapt loop, until the task is complete or the agent needs help. In a safe local exercise, use a failing test to show how the actual result informs the next action. Do not accept a completion summary in place of verification.

[Chapter overview](../README.md) · [Next section](../04-take-your-first-turn-with-github-copilot/manuscript.md)
