# Give the agent a way to act

**Status:** Draft manuscript

The worker knows what to inspect. They still need a route to the assignment board or Fabric item.

### 05.01 · What is an MCP server?

Picture a service counter with a menu of requests. A **Model Context Protocol server** exposes capabilities to a compatible client. A tool has a name and input schema; a call returns a result. Servers can also supply resources and prompts. Permissions and approvals remain with the actual client and service. [MCP tools specification, 2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)

Use the organization's approved connection, configured by the organizer. Inspect its available tools and choose a read-only retrieval of the known training work item or lakehouse metadata. Record client/server versions, tool name, caller and object identifier. Never record tokens. If that operation is unavailable, stop the live step.

Ask the coding agent to retrieve the training work item's acceptance and source identifier. Expand its call; compare the inputs and returned record with the board. The agent's interpretation is separate from that evidence.

On paper, suppose the tool returns “source Customers; state New,” and the agent says “source access verified.” What is missing? A work record naming data is not a runtime read. A tool supplies a capability, not automatically correct judgment. The procedure book comes next.

[Chapter overview](../README.md) · [Next section](../02-teach-the-agent-a-procedure/manuscript.md)

