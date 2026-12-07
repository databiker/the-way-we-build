# From model to agent

**Guide ID:** 01.08

**Status:** Draft manuscript

An **agent** combines a model, tools and software that coordinates their use. Unlike a standalone model response, it can act, observe the result and choose what to do next.

For example, a name-display function should return “Ada” without a trailing space when the last name is empty. The agent reads the code, edits the function and runs a test. The result helps decide what happens next. If the name is still wrong, the worker inspects the failure and adjusts the repair.

That repeated connection is the **agent loop**: think, act, observe and adapt. The coordinating software is often called the harness. [The agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

This is a possible walkthrough, rather than a transcript of a completed agent run. We can already identify the important pieces: the requested result, the action taken and the result observed.

The loop can also stop to ask for information or help. We remain responsible for deciding whether the finished change meets the request.

**An agent can use results to choose its next action. We can inspect those results too.**

Now let's meet a tool that brings these pieces together.

[Topic overview](README.md) · [Supporting research](research/01.07-watch-the-agent-work.md)
