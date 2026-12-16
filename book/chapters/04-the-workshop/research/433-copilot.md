# [What is GitHub Copilot?](https://github.com/databiker/the-way-we-build/issues/433)

GitHub Copilot is an AI assistant. Its desktop app can answer questions and use tools to read or change files within the permissions you grant.

As of December 15, 2026, [GitHub’s app guide](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app) says you need a GitHub account to sign in. You can work in a local folder without hosting the project on GitHub. The app [syncs local sessions to your account](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/session-data#session-syncing) by default where policy permits.

Open [Chats](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions#using-chats) for a general question like “How do I find repeated lines in a file?” The app saves the conversation without setting up a dedicated workspace. Click its name to return.

To answer “Which lines repeat in *my* file?” start a session in the folder containing that copy. Beside **Sessions**, choose **Open local folder**. Under [Start session in](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions#starting-a-session), select the folder and choose **This computer**. Name the file in your request. To continue, click the existing session under that folder in the sidebar. Check the previous exchange if several sessions use the same folder.

**Try it.** In a new local folder, put `oak`, `ash` and `oak` on separate lines in `test.txt`. Start a session there and ask which word repeats in `test.txt`. Switch to Chats. In a text editor, replace both occurrences of `oak` with a word you keep out of the conversation. Save the file. Reopen the session and ask Copilot to reread `test.txt` and answer again. Expect `oak` in the earlier reply and your new word in the next. If both say `oak`, check which file Copilot read and when. Even the right conversation can contain a stale answer.
