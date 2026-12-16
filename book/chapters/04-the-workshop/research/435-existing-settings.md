# [What has already been configured for me?](https://github.com/databiker/the-way-we-build/issues/435)

An app fills in choices for a new session using defaults, preferences and policies. A resumed session can restore an earlier choice. The label alone can’t tell you who chose it.

As of December 15, 2026, [Copilot in VS Code](https://code.visualstudio.com/docs/agents/run/approvals) starts with **Manual permissions** by default. You can set the starting level in `chat.defaultConfiguration`. Your organization can [set that default by policy](https://code.visualstudio.com/docs/enterprise/policies) and still let you choose another level for a session.

To trace a setting, compare **User** and **Workspace** in the [Settings editor](https://code.visualstudio.com/docs/configure/settings). For settings that allow it, the project can override your personal preference. Search `@modified` in each tab. Even an explicit choice identical to the built-in value can appear there. Use `@haspolicy` to find settings your organization controls.

Before asking for an edit in the [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), check three things separately.

1. **Location.** Check the environment picker. For local work, look for **This Computer**.
2. **Folder.** Check the project and working copy. For a single Git repository, **Branch** edits the selected folder directly. **New Worktree** puts edits in a separate directory.
3. **Approval.** Check the session’s permission level. Even with **Manual permissions**, a saved approval can let a matching command run without asking. For local Copilot sessions, inspect `chat.tools.terminal.autoApprove` under **User**. Workspace settings cannot supply those rules.

If the folder is wrong, correct it and recheck the other two. Keep any selection that already fits the task.

**Try it without sending anything.** With Manual as the starting level, resume a Copilot session last set to Assisted. Then open **New Session** for the same project. Expect Assisted first and Manual second. A session left on Manual would hide the difference.
