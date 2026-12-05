# Teach the agent a procedure

**Status:** Draft manuscript

A service counter enables action. A procedure book helps the worker decide what to check.

### 05.02 · What is a skill?

A **skill** is discoverable task-specific guidance, sometimes including scripts and references. It does not grant permissions or add an external tool. VS Code supports project skills with a SKILL.md file. [VS Code: Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)

In the Chapter 4 training repository create .github/skills/verify-shortcut/SKILL.md:

```markdown
---
name: verify-shortcut
description: Create or verify the approved training customer shortcut.
---
Read the work order and recorded source/destination IDs.
Inspect existing state and the supported identity path before changing it.
Use only approved tools and the disposable target.
Verify the exact target, expected records, intended read and denied case.
Keep acceptance fixed; inspect failed evidence before bounded repair.
Allow two repairs or 30 minutes. Stop for missing access.
Record calls, checks, unknowns and reset state in the work item.
```

Add a short .github/copilot-instructions.md pointing to the work record, this procedure and Chapter 3's acceptance example. Keep the full procedure on its shelf. Check your client's documented skill support and open a fresh session to test discovery. If it cannot find the procedure, record the failure rather than quietly pasting everything into chat.

Compare the work order, skill and tool: desired result, recurring method, callable capability. Have the reviewer check that the procedure preserves the original source and access boundary. A shorter prompt helps only when the result still meets acceptance.

[Chapter overview](../README.md) · [Next section](../03-repeat-the-mission/manuscript.md)

