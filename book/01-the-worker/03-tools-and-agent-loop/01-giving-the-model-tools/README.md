# Giving the model tools

**Guide ID:** 01.07

**Status:** Illustrated draft

How can a model read a file that you have not pasted into the conversation?

A **tool** gives the system around the model a callable capability: search for a file, read its contents, edit it or run a test. The model can request that capability. A file-reading tool supplies information; an editing tool changes something outside the response. [How tools work](https://code.visualstudio.com/docs/agents/concepts/tools)

![A permitted file read: the model requests Read meeting.txt, runtime software checks permission and runs a file-reading tool, and the file's Tuesday, 10:00 result returns through the runtime as context for the model's answer.](01.07-giving-the-model-tools.png)

Follow the request across the picture. You ask, “When is the meeting? Read meeting.txt.” The model requests a read. The **runtime** is the coordinating software, also called the **harness**: it applies permission rules and routes the request to the tool. The tool reads the file, and the runtime returns its output to the model. The model can now use that output in its answer. The three stations show responsibilities, not three physical machines. [How the harness coordinates a turn](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

Here the returned text says “Tuesday, 10:00.” The request slip alone would not tell us that. This is a constructed successful read, not a recording of an agent session. If the file is missing or access is denied, a failed read supplies no evidence of the meeting time; the model should report the gap instead of inventing an answer.

Having a reading tool does not by itself provide an editing capability or permission to change the file. The tools offered to the model and the access allowed in the environment constrain what it can do. If an approval prompt appears, inspect the requested action and its target before allowing it. Some calls can run without a prompt. Ordinary approval lets an action run within existing access limits. Approving a separate request for more access can change those limits where permitted; inspect that as a separate decision. [Approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals#how-approvals-work) · [Requests for more access](https://code.visualstudio.com/docs/agents/run/agent-sandboxing#control-approval-and-fallback-behavior)

Keep three things separate when watching an agent: **what it requested, what actually ran and what came back**. “I changed the file” or “the test passed” is a claim to check against the action, resulting file and test output. In VS Code, you can expand tool calls to inspect their inputs and outputs. [Review tool calls and results](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

If the picture stopped at “Read meeting.txt,” could you answer the meeting question? What evidence would still be missing?

**The model requests. The runtime coordinates. The tool acts. Its result gives the model something new to work with.**

Next, [look inside a tool call](../02-what-does-a-tool-call-look-like/README.md) to see how the requested operation and its inputs are represented.

[Topic overview](../README.md) · [Supporting research](research.md)
