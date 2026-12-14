# How do GitHub, Copilot, chat, project folders and agent sessions fit together in the desktop app?

Checked 13 December 2026. Scope is the GitHub Copilot desktop app.

- **D** · [About GitHub Copilot](https://docs.github.com/en/copilot/get-started/about-github-copilot) · Product definition. [Where to use it](https://docs.github.com/en/copilot/get-started/where-to-use-github-copilot) covers the desktop app and editors.
- **C** · [What is GitHub?](https://docs.github.com/en/get-started/start-your-journey/what-is-github) · Hosting project history and collaboration.
- **B** · [GitHub Copilot app quickstart](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app) · Connecting a folder and navigating Projects and Sessions.
- **A** · [Session controls](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) · Starting a session, modes, permissions, choosing a model, chats and session history.

- **W** · [Git working trees](https://git-scm.com/docs/git-worktree) and [Git history](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F) explain working copies and recorded versions.

## Findings

GitHub hosts shared project files and change history. Its Copilot product is available in several places, including a desktop app. In that app, GitHub documents connecting a local folder or a repository and returning to active sessions. The quickstart also identifies Projects as a place to organize several sessions.

## Cross-check and limits

Compare one conceptual question in Chats with a folder-specific task. Chat history is saved, while an agent session can have a working copy. A local folder suffices for the latter. This says nothing about offline processing, account requirements or which tools a particular chat has.
