# How does the software around a model coordinate input, tool requests, permissions and results?

Checked 13 December 2026. Scope is the GitHub Copilot desktop app.

- **F** · [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) · Responsibilities, permission checks and provider roles. Use this conceptual source separately from app-specific UI.
- **A** · [Session controls](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) · Starting a session, modes, permissions, choosing a model, chats and session history.
- **E** · [The agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) · Copilot CLI architecture, tool requests and subsequent turns in the SDK example.
- **T** · [Local comparison](../evidence/README.md) · A controlled file lookup, independent of any model.

## Findings

F defines the harness by its work before and after the model responds. A connects the desktop product to the CLI, and E explains the request, tool and result cycle. Together these establish responsibilities. The SDK’s internal event names and the VS Code menus do not establish this desktop app’s exact trace.

## Cross-check and limits

Keep the request to read June/rules.txt fixed. A refusal to authorize this call prevents a read through it. Approval permits an attempt. T shows that a lookup can still fail. No public source gives the exact request or result for a private session. Other ways of supplying the same words remain possible.
