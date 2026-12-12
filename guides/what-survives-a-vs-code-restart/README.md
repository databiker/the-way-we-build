# What survives when VS Code restarts halfway through an agent task?

![Two local Copilot sessions at update time. One resumes working and the other awaits confirmation. Below, a CSV row and a tool receipt show how to check a completed edit.](guide-295.png)

VS Code 1.150 can continue an **active local Copilot harness session** after an editor update. A session already waiting for a tool confirmation or an answer needs your input. VS Code warns about those sessions before restarting. Check which host and harness own the session before applying this behavior to your work.

The setting is `chat.agentHost.resumeSessionsAfterRestart`. The default covers restarts such as an update. Choose `afterShutdown` to include quitting and reopening VS Code, or `off` to disable automatic continuation. Reopening a conversation gives you its recorded history. A particular tool call can still have an uncertain outcome.

| After reopening | What to check |
| --- | --- |
| The last message requested a change | Open the working directory or worktree the session used. Inspect the file or diff for the requested change. |
| A tool was running when the editor closed | Compare its recorded result, if available, with the destination. A write may have finished before its result appeared in chat. |
| A confirmation or question was pending | Review the proposed action and current state, then answer if it still makes sense. |

**Try it in a disposable CSV.** Ask for a single row with a unique ID. After a completed edit and an editor restart, count matching rows in the session’s worktree. In a second trial, stop at a confirmation for a different row and restart. Compare the session state, recorded tool result and actual row count. If the row is present once, another append would duplicate it. If it is absent, first check whether the resumed session is still working before requesting another append.

The illustrated update display and receipt are explanatory drawings. The CSV trials are exercises for the reader.

## Sources

- [VS Code 1.150 release notes on resuming agent sessions](https://code.visualstudio.com/updates/v1_150#_resume-agent-sessions-after-vs-code-restarts)
- [VS Code documentation on managing agent sessions](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)
- [VS Code documentation on session history](https://code.visualstudio.com/docs/agents/run/sessions/session-history)
