# What is an MCP server?

**Guide ID:** 05.01

**Status:** Draft outline

Explore what an MCP server exposes and verify a read-only tool result.

A compatible AI client can request capabilities exposed by a **Model Context Protocol (MCP) server**, for example to inspect a source or work item. These can include tools, resources or prompts. Which capabilities are available, and which actions are permitted, depends on the client and its configuration.

Open an approved ADO or Fabric MCP connection in the training environment. Ask for one read-only discovery operation and pause at the returned result. Have the reader inspect the evidence and distinguish the information returned by the tool from the agent's interpretation. What would happen if the connection lacked permission?

MCP makes capabilities accessible; it does not make them automatically authorized or correct.

[Topic overview](README.md) · [Supporting research](research/05.01-give-the-agent-a-way-to-act.md)
