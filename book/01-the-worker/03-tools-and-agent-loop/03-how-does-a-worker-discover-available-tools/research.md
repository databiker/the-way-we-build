# Research · How does a worker discover available tools?

[Guide 01.27](README.md)

## Question and supported answer

How does a worker discover available tools? The runtime exposes tool definitions; names, descriptions and input schemas help the model choose and construct a request. Availability and permission to execute a particular call are separate. A tool's existence elsewhere says nothing about this session's access.

## Verified evidence

Operational documentation opened and relevant sections read on **2026-12-08**. Current Microsoft pages report an update date of 2026-12-02. These findings support the conceptual explanation; no particular installed product version was exercised.

- **01.27 — Discovery and definitions.** Model Context Protocol maintainers, [Tools, specification version 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools), “Listing Tools,” “Calling Tools” and “Data Types → Tool.” The client discovers tools through `tools/list`; invocation uses `tools/call`. Definitions contain `name`, descriptive metadata and `inputSchema`. Limit: MCP is one protocol; the model is not necessarily the component making the list request. Our readable `path: text, required` is a teaching summary, not a literal JSON Schema or complete MCP exchange. No schema is claimed to confer permission.
- **01.27 — Offered versus existing capability.** Microsoft, [Understand tools in AI agents](https://code.visualstudio.com/docs/agents/concepts/tools), “How agents choose tools” and “Control which tools are available.” Models choose enabled tools using the task and context; availability depends on the harness and its tool sources. Limit: names and selection controls vary by harness. The catalog is an illustration, not a real product UI.
- **01.27 — Availability, ordinary approval and additional access.** Microsoft, [Manage approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals), “How approvals work,” and [Sandbox Copilot agent sessions](https://code.visualstudio.com/docs/agents/run/agent-sandboxing), “Choose the scope of a path approval” and “Control approval and fallback behavior.” Reopened on 2026-12-08 after integration review. Ordinary action approval operates within existing access limits; a separate path-access approval can add access, and a separate outside-sandbox approval can remove sandbox restrictions for its scope. Limit: these additional requests depend on configuration and organization policy; they are not guaranteed to be offered or granted. Workspace read allowed / outside workspace blocked remain chosen current rules for the picture.
- **01.27 — Reader's operational check.** Microsoft, [Use tools with agents](https://code.visualstudio.com/docs/agents/run/tools), “Manage available tools” and “Add tools.” Copilot sessions expose a Tools tab in Agent Customizations; missing tools can require enablement, connection or authentication. Limit: guidance is specifically for the Copilot harness. Inspecting the list and approving a call are distinct actions; neither guarantees successful execution.

## Teaching decisions and alignment

Use an ordinary file task, requiring no data-platform knowledge. The picture makes three distinctions visible: offered catalog versus absent capability; purpose versus required input; tool availability versus permission on a target. `read_file`, `search_files`, `send_email` and `meeting.txt` are constructed examples. No successful read, meeting time, measured selection quality or completed live exercise is claimed.

Read-only prerequisite context: 01.07 at `f9c4ea08426626a4a8b070fe64b08bd1717f365f`, and 01.26 at `d157dc34cacc0ed360c230aa6081d14d13e278a4`. Terms runtime/model/tool and example spelling align. This guide defines its own terms and stands alone. Findings develop 01.27's existing outline without requiring changes to other guide scopes. The next guide owns interpretation of tool results.

Integration correction on 2026-12-08: the earlier unqualified claim that approval cannot expand access is superseded by the ordinary-action versus separate-access-request distinction above. Guide 01.27 now aligns with corrected 01.07 inspected in aggregate `c3dfe0b0df2e5cc914f4c2a7990becbb3acd2cc3`; no sibling guide is edited. The artwork still depicts example current rules and needs no change. Material prose/evidence correction returns 01.27 to Illustrated draft pending renewed independent review.

## Open questions and limits

No material evidence gap for this conceptual draft. No claim about every runtime's discovery strategy, automatic discovery quality, or exact tool inventory. Product controls should be reverified when adapting this explanation into a live walkthrough. The comprehension question is proposed practice with an explained answer, not an executed agent test.
