# [What is an agent definition file?](https://github.com/databiker/the-way-we-build/issues/443)

An agent definition file gives the software running a model a reusable setup for one role. In [VS Code’s Copilot harness](https://code.visualstudio.com/docs/agent-customization/custom-agents) as of December 15, 2026, discovering the file makes the role available. Selecting it adds the Markdown body to the model’s instructions and applies settings from the YAML header. You can use the role directly without delegating to another agent.

This example for `.github/agents/reviewer.agent.md` keeps the [documented Reviewer profile’s](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) header and shortens its instructions.

```markdown
---
name: Reviewer
description: Review changes without editing files
tools: ['read', 'search']
---
Flag untested error paths. Cite the file and line. Do not edit files.
```

`name` labels the menu entry. `description` explains when to use it. The harness reads `tools` to offer reading and search. Deleting “Do not edit files” changes what the model is asked to do. It cannot add an editing tool.

Check which settings reach the running agent. The VS Code editor recognizes `strict-tools-list`, a request to exclude unlisted default tools, but VS Code drops that field when converting the file for Copilot.

If several roles need the same test checklist, put it in a [skill](https://code.visualstudio.com/docs/agent-customization/agent-skills). Copilot can load the procedure from `SKILL.md` on demand. Give review its own profile when it needs a different set of tools.

**Proposed check.** With editing available in the workspace, ask Reviewer to review the same file in two fresh chats. Add only `edit` to `tools` for the second. Compare the first requests in [Chat Debug](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view). Expect the instruction in both and an editing tool definition only in the second. The file could remain unchanged in both.
