# How does an agent know when to stop?

**Guide ID:** 01.30

**Status:** Illustrated draft

An agent can keep reading, changing and checking. What makes the next step “report the result” rather than “try again”?

It needs a **stopping condition**: an observable reason to end or pause the current work. The model compares the requested outcome with the information and tool results it has. The **runtime**, the software coordinating the agent loop, applies configured permission rules and can enforce limits. In VS Code's documented loop, a model can request another tool, ask for input or finish after receiving a result. None of those choices guarantees that its judgment is correct. [How a runtime handles the next step](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

![Three possible runs of correcting “Bring teh book.”: readback and two passing checks lead to reporting completion; a write-denied result and unchanged text lead to pausing for the owner; two failed checks exhaust a two-attempt budget and lead to stopping retries with an evidence handoff.](01.30-agent-stopping.png)

The picture shows **three possible runs**, not three stages of one run. Each starts with the same small request: fix “teh” in `note.txt`, keeping the other text unchanged. These are constructed examples, not a recording of an executed agent session.

In **Checked success**, the worker reads the file back after the edit. The returned text is “Bring the book.” Comparing it with “Bring teh book.” supports both checks: the typo is fixed and the other text is unchanged. The worker can report that this request is complete and identify the readback as evidence. It should stop editing once the requested outcome is met; extra rewrites could introduce new mistakes. Passing these checks supports this tiny correction, not every possible claim about the file. The person still decides whether to keep the changes. [Reviewing agent results](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control)

In **Missing permission**, the tool returns “Write denied”. The unchanged sheet shows that the correction has not happened in this example. Another guess at the spelling cannot supply permission. Pause the blocked action and tell the owner what needs authorization or an approved alternative. The runtime's access controls enforce the boundary; writing “you may edit” in a prompt does not grant access. If there is other authorized work that helps the same goal, it can continue, but the worker must not claim the blocked edit is complete. [Permissions in the agent runtime](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

In **Attempt limit reached**, each attempt includes an edit and its check. Both checks failed, and the agreed budget was two attempts. The worker stops retrying and reports the work as incomplete. Two is only an illustrative limit; choose a budget suited to the task. Repeated attempts can add cost and compound errors, so feedback and a stopping condition are useful controls. A limit bounds the work; it does not make the final attempt correct. [Feedback, blockers and iteration limits](https://www.anthropic.com/research/building-effective-agents#agents)

Set these conditions before starting. For this example, a useful instruction would be:

> Fix only “teh” in `note.txt`. Read back the result and check that the remaining text is unchanged. If writing is denied, pause and report it. After two unsuccessful edit-and-check attempts, stop and hand off what you found.

This is a proposed way to bound an assignment, not a product setting or a command to run. An instruction asks the model to respect the budget. Where a runtime offers enforced limits, configure them there; supported controls vary. You can also stop an agent that is taking the wrong approach. [Keeping control of the session](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control)

A useful **handoff** leaves enough evidence for the next decision: what was requested, what changed, which checks ran and their results, what remains uncertain, and why work paused or ended. For a failed repair, include the latest file and failure details, not just “I tried twice”. Asking the person who can authorize access or choose a new approach is **escalation**. Resume after that decision; do not silently grant yourself more attempts or broader access. These handoff fields are our recommended practice.

Read the three panels again. Which one supports “the typo is fixed”? Only the first. The other two support an honest explanation of why work stopped. A confident final message is not a substitute for the file and checks.

**Stop with a reason and evidence. Completion, a blocker and an exhausted budget are different outcomes.**

Next, [what does agent autonomy mean?](../08-what-does-agent-autonomy-mean/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
