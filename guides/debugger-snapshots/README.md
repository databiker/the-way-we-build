# Can an agent see a bug that has already disappeared?

![A debugger shows zero at capture and eight after execution resumes. The agent's snapshot still shows zero.](guide-294.png)

A fleeting failure leaves two different questions. What did the program do at the breakpoint? What happened between the breakpoint and the symptom? A debugger attachment can answer the first. To investigate the second, capture another moment, consult a trace, or reproduce the transition.

In VS Code 1.150, open Chat and select **Add Context (+) → Debug Session**. A full session attachment includes the call stack, breakpoints, watch expressions, loaded variables and recent Debug Console output. While paused, you can choose a particular variable, scope or evaluated expression for a narrower question. Review the captured values before sending.

| Evidence | What it establishes |
| --- | --- |
| Source file | The branches the code allows. Several can be consistent with the same final value. |
| Selected frame and stack | The call being inspected and its callers at capture. |
| Evaluated watch | The value of that expression in the selected frame at that moment. |
| Another observation | A second value can establish a change. Finding the write responsible may require a breakpoint or trace at the write itself. |

**Try the boundary.** Pause inside `allocate` while `remaining` is zero. Attach its evaluated value to chat, resume, and let the program change it to eight before sending. Ask what value the attachment establishes. Zero is supported at capture. Eight needs a later observation. A fresh pause and attachment supply that evidence. Attaching a snapshot gives chat a record to inspect and leaves debugger operation with the developer.

The figure uses “bug” for the transient symptom. A symptom disappearing says nothing by itself about whether the underlying defect is fixed. The controls and dials are illustrations.

## Sources

- [VS Code 1.150 release notes, Add debug session context to chat](https://code.visualstudio.com/updates/v1_150#_add-debug-session-context-to-chat)
- [VS Code documentation, Add debug session context](https://code.visualstudio.com/docs/chat/copilot-chat-context#_add-debug-session-context)
