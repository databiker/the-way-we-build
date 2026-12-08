# What does the worker learn from a tool result?

**Guide ID:** 01.28

**Status:** Illustrated draft

You ask an AI worker to check whether `note.txt` fits a 30-word limit. It requests a word count. What can it conclude when the tool returns?

A **tool result** supplies an observation the model can use for its next step. The **runtime**, the coordinating software around the model, captures the output and returns it as context. Here, “learns” means receiving information for the current task. The model still has to interpret that information against your goal. [How a harness returns results](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

![Three alternative returns for counting words in note.txt: a successful measurement of 42 words supports 42 greater than 30, an error says File not found and leaves the count unknown, and missing output provides no count. Each result points to what the model can conclude.](01.28-tool-result.png)

Read the task ribbon first: the note must contain **at most 30 words**. The three panels show alternative returns for the same request, not three calls made in order. These are constructed examples, not a recorded session or an installed word-count tool. `success` and `words` are simplified labels; actual tools package their output differently. For example, the Model Context Protocol (MCP), a standard for connecting tools, supports both content and structured values in results. [Tool result formats](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool-result)

In **Measured**, the returned ticket says `success: true` and `words: 42`. The operation completed successfully, but the note is over the limit: **42 > 30**. A green success flag alone could not answer the user's question. It is the count, compared with the requirement, that supports the conclusion. The illustrated counter stands for software measuring the file, not the model guessing its length.

In **Error**, the result says “File not found.” That is useful feedback about this attempt, but it supplies no word count. The model should keep the count unknown and check the requested path or ask where the file is. It should not report zero words or invent a successful check. MCP distinguishes execution errors from normal output and recommends returning error details so the model can adjust its next action. [Error handling](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)

In **Missing output**, no count is available. An absent count is not a measurement of zero. It also does not, by itself, identify a failure: a call might still be running, its output might be hidden, or that tool might intentionally return nothing on success. Inspect the call's completion state and full result, then its documented output format. A returned `words: 0` would be a different observation. In VS Code's Copilot sessions, expand a tool call to inspect its inputs and output. [Review calls and results](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

Before relying on a measurement, check **what was measured**. Did this result belong to the call for `note.txt`, and was it measured after the latest edit? A count of another file or an earlier version cannot establish the current note's length. Tools can also be wrong; a returned value is evidence to assess, not a guarantee. For an important check, inspect the file and confirm the result independently using the agreed counting rule.

Try reading the picture with the number changed to 28. Which conclusion changes? “Over the limit” becomes “Within the limit.” The error and missing-output panels still leave the count unknown. This is a reading exercise; no software setup or execution is required.

**A result tells you what came back. Compare that evidence with the goal before claiming the task succeeded.**

Next, [from model to agent](../05-from-model-to-agent/README.md): how does the worker use a result to choose another action?

[Topic overview](../README.md) · [Supporting research](research.md)
