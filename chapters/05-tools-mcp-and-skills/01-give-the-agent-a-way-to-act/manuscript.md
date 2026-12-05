# Give the agent a way to act

**Status:** Draft outline

Explore what an MCP server exposes and verify a read-only tool result.

### 05.01 · What is an MCP server?

Return to the shortcut assignment. Our engineer needs to inspect a source or work item in another facility. Instead of sending them there manually, show a controlled service counter: a compatible AI client can request capabilities exposed by a Model Context Protocol (MCP) server. These can include tools, resources or prompts. Which capabilities are available, and which actions are permitted, depends on the client and its configuration.

Open an approved ADO or Fabric MCP connection in the training environment. Ask for one read-only discovery operation and pause at the returned result. Have the reader inspect the evidence and distinguish the information returned by the tool from the agent's interpretation. What would happen if the connection lacked permission?

MCP makes capabilities accessible; it does not make them automatically authorized or correct.

[Chapter overview](../README.md) · [Next section](../02-teach-the-agent-a-procedure/manuscript.md)
