# From model to agent

**Guide ID:** 01.08

**Status:** Illustrated draft

You ask an AI worker to fix a name-display function. When the first name is Ada and the last name is empty, it should display `Ada`, with no trailing space. What turns a suggested fix into work the system can carry out and check?

An **agent** combines a model, tools and coordinating software to work toward a goal. The model can choose a tool call, receive its result and use that evidence to decide what to do next. The coordinating software is the **runtime**, often called the **harness**. It connects the model to context and tools and keeps the work moving between calls. [How the pieces fit together](https://code.visualstudio.com/docs/agents/concepts/agents#how-the-concepts-fit-together)

![The agent loop connects a model that chooses the next action, a runtime or harness that coordinates calls and results within permissions, and tools that read, edit and check. Tool calls travel right toward tools; results return left as context. A failed extra-space check leads to revising the edit and checking again.](01.08-model-to-agent.png)

Follow the picture's upper arrows. The **model** proposes a call; it does not directly reach into the file. The **runtime** applies the configured permission rules and invokes the requested **tool**, the software that performs the operation. Follow the lower arrows back: the runtime captures the result and supplies it as context for the next model request. The returned information can change the model's next choice. [Follow a turn through a harness](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

The illustrated person stands for the model's decision-making role; the tray and gate stand for coordination and permissions. These are teaching symbols, not the system's physical parts. A suggestion such as “remove the extra space” is still only text until a tool actually changes the file. Tool calling separates a model's request from the application's execution and returned output. [The tool calling flow](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow)

For the small repair, a possible sequence is:

| Action carried out through a tool | Returned observation | What it supports next |
| --- | --- | --- |
| Read the function and its existing checks. | It always inserts a space between first and last names. | Choose an edit for the empty-last-name case. |
| Apply a first edit, then run the checks. | The Ada case still fails: an extra space remains. | Inspect the attempted repair and revise it. |
| Apply a revised edit, then run the checks again. | The empty-last-name case returns `Ada`; the full-name case still returns `Ada Lovelace`. | Report the change and these check results for review. |

This is a **constructed walkthrough**, not a transcript of an executed agent run. Reading, editing and checking are separate calls; the table groups some of them to show how one result informs later work. No installation or programming is needed to follow it.

The red **Observation** ticket is the turning point. “FAIL: extra space remains” contradicts the goal, so the **Next choice** ticket says to revise the edit and check again. This repeated connection is the **agent loop**: **think** about the goal and available evidence, **act** through tools, **observe** the returned result and **adapt** the next action. These words describe the mechanism; they do not promise a visible transcript of the model's private reasoning. A task may require many calls or only a few. [The agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

A loop makes feedback possible; it does not guarantee a correct repair. A model can misread a failure or repeat an ineffective action. If a call is denied or a needed file cannot be found, the agent may need to ask for help instead of continuing. When it reports completion, inspect the actual change and the checks it ran. The two named cases above support a limited claim about those cases, not every possible name. You remain responsible for deciding whether the result meets your request. [Reviewing agent work](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control)

Try following the return arrows with a different ticket: “Permission denied; file unchanged.” Would another check prove the repair worked? No: the reported edit did not happen. The next useful step is to resolve the blocked action or ask for help. This is a reading exercise, not a software task.

**An agent connects decisions to actions, then uses the results to choose what happens next.**

Next, [how does an agent make a plan?](../06-how-does-an-agent-make-a-plan/README.md): how can it organize those choices before the results are known?

[Topic overview](../README.md) · [Supporting research](research.md)
