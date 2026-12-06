# Watch the agent work

**Status:** Draft manuscript

The engineer has a question and a place to work. Now we put a toolbox beside the desk.

### 01.07 · Giving the model tools

Knowing how to repair something does not turn the screwdriver.

A **tool** gives the working system a way to act: search for a drawing, read a file, edit code or run a check. The model requests an action; the software around it carries out a permitted call and returns the result. Available tools and access determine what can happen. [How tools work](https://code.visualstudio.com/docs/agents/concepts/tools)

Return to the cabinet. A search locates the drawing index; a file read brings its contents to the desk. These are actions with results we can inspect.

Code works the same way. Saying “I changed the function” does not edit a file. Saying “the test passed” does not run a test. An edit and a check each need an actual action.

When a tool asks for approval, inspect its action and target before allowing it.

**Tools connect the model's suggestions to work in the environment.**

### 01.08 · From model to agent

Give the engineer a small job: a name-display function should show “Ada” when no last name is supplied. Today it leaves an extra space.

The worker reads the code, finds where the space comes from, makes a small change and runs a check. The result helps decide what happens next. If the name is still wrong, the worker inspects the failure and adjusts the repair.

That repeated connection is the **agent loop**: think, act, observe and adapt. A model, tools and the software coordinating their use form an **agent**. The coordinating software is often called the harness. [The agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

This is a possible walkthrough, rather than a transcript of a completed agent run. We can already identify the important pieces: the requested result, the action taken and the result observed.

The loop can also stop to ask for information or help. We remain responsible for deciding whether the finished change meets the request.

**An agent can use results to choose its next action. We can inspect those results too.**

Now let's meet a tool that brings these pieces together.

[Chapter overview](../README.md) · [Next section](../04-take-your-first-turn-with-github-copilot/manuscript.md)

