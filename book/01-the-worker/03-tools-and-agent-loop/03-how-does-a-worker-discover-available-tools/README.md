# How does a worker discover available tools?

**Guide ID:** 01.27

**Status:** Illustrated draft

You ask an AI worker, “Read meeting.txt.” How does it know whether it has a file reader, and what information that reader needs?

The **runtime**, the coordinating software around the model, makes tool definitions available for the session. Think of these as a catalog of capabilities the model can request. The model chooses from the enabled tools using your task and its current context. A tool that exists in another application may be absent here. [How agents choose tools](https://code.visualstudio.com/docs/agents/concepts/tools#how-agents-choose-tools)

![An illustrated session catalog offers read_file and search_files while send_email is not offered. A magnifying glass opens the read_file definition: its purpose is reading file text and its required path input is text. The chosen meeting.txt path leads toward a separate runtime permission ledger allowing workspace reads and blocking reads outside it.](01.27-tool-discovery.png)

Start with the open catalog on the left. `read_file` offers to read a file's text; `search_files` offers to find files by name. For the pictured request, reading is the direct match. If the file's location were unknown, finding it could be a useful earlier step. The descriptions explain when a capability fits; a familiar-looking name alone is insufficient.

The middle card opens up the selected definition. Its **name** identifies the operation. Its **description**, shown as “Purpose,” explains what it does. Its **input schema** describes the inputs it accepts: here, `path` must be text and must be supplied. `path = meeting.txt` fills that requirement. Knowing the shape of the request does not establish that the file exists or contains the answer. Tool definitions in the Model Context Protocol (MCP), one standard for connecting tools, carry a name, description and input schema. [Tool definition fields](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool)

Where does the catalog come from? In MCP, the connecting software asks a tool server for its list with `tools/list`. That is discovery; `tools/call` is a separate request to invoke one tool. The model need not send the discovery message itself. The runtime obtains definitions and presents the relevant capabilities to it. Other systems can supply definitions differently; the wooden catalog represents that information, not a screen every product displays. [Listing and calling tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#listing-tools)

Now look at the right-hand ledger. Being offered `read_file` lets the model request a read; it does not grant access to every file. In our example, the rules permit workspace reads and block reads outside that folder. These are chosen teaching rules, not universal defaults. The runtime applies the actual session's permissions to the requested action and target. Some calls need approval; others can proceed under existing rules. Ordinary tool approval lets a call run within existing access limits. Approving a separate request for more access can change those limits where permitted; inspect that request separately. [How approvals work](https://code.visualstudio.com/docs/agents/run/approvals#how-approvals-work) · [Requests for more access](https://code.visualstudio.com/docs/agents/run/agent-sandboxing#control-approval-and-fallback-behavior)

The closed `send_email` drawer shows a different limit: that capability is not offered in this session. Naming it in a prompt does not add it. In VS Code's Copilot harness, you can inspect the session's tools in the Agent Customizations editor's Tools tab. If a needed capability is missing, check its setup, connection and authentication; making it available and approving its actions are separate decisions. [Manage available tools](https://code.visualstudio.com/docs/agents/run/tools#manage-available-tools)

This is a constructed discovery example, not a recorded file read. To check your understanding, suppose the task changes to “Read a file outside the workspace.” Which tool description still fits? Which pictured rule prevents the call from proceeding? The read capability fits, but its presence cannot override the blocked target. No file contents have been returned yet.

**Discover what is offered, read what it does and what inputs it needs, then check whether the particular action is permitted.**

Next, [what does the worker learn from a tool result?](../04-what-does-the-worker-learn-from-a-tool-result/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
