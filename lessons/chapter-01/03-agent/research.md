# Which parts of a coding task can an agent perform through tools, and what distinguishes that from a reply alone?

Checked 13 December 2026. Scope is the GitHub Copilot desktop app.

- **A** · [Session controls](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) · Starting a session, modes, permissions, choosing a model, chats and session history.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **T** · [Local comparison](../evidence/README.md) · A controlled file lookup, independent of any model.

## Findings

GitHub documents a task producing several model calls as tool results come back. A identifies the desktop app’s dependence on the CLI and lists file tools. F shows why a text box cannot establish the available actions. A direct response can also finish a task in one turn.

## Cross-check and limits

T failed for the singular filename, then returned the rule with the plural filename. The file existed throughout. The retry is a possible agent response to evidence. Neither a retry nor a correct diagnosis is guaranteed. The test contains no write and makes no claim about a live Copilot run.
