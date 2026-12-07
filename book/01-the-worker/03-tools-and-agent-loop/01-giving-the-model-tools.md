# Giving the model tools

**Guide ID:** 01.07

**Status:** Draft manuscript

A **tool** gives an agent a way to interact with its environment: search, read a file, edit code, query data or run a test. The model requests an action; the runtime invokes a permitted tool and returns its result. Available tools and access determine what can happen. [How tools work](https://code.visualstudio.com/docs/agents/concepts/tools)

For example, a file-search tool returns matching paths, and a file-read tool returns contents. An edit and a test command each require an actual action. A statement that a change was made or a test passed is not evidence that it happened.

When a tool asks for approval, inspect the action and its target before allowing it.

**Tools connect generated instructions to observable actions in the environment.**

[Topic overview](README.md) · [Supporting research](research/01.07-watch-the-agent-work.md)
