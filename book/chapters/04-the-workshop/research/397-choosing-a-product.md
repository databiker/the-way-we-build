# [When would I use GitHub Copilot, Claude Code or Codex?](https://github.com/databiker/the-way-we-build/issues/397)

A model provider such as Anthropic supplies a model that generates replies and requests actions. If you select Claude in Copilot, Copilot still assembles the instructions, checks permissions and runs the tools. Starting a cloud task changes where those tools run and which files they can reach.

> Quote the first line of the root `README.md` with its path and line number. Change nothing.

These options are documented as of December 15, 2026.

- [GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) lets you restrict the model to local file and directory reads with `--available-tools=view`. Permission rules separately allow or deny reads. In this repository, `copilot instruction list --json` in version 1.0.126 identified `.github/copilot-instructions.md`.
- [Claude Code in a local terminal](https://code.claude.com/docs/en/how-claude-code-works) can search uncommitted files and load `CLAUDE.md` instructions. Manual mode asks before most edits and shell commands. Its saved transcript lets you inspect tool calls and results.
- [Codex Cloud on the web](https://learn.chatgpt.com/docs/environments/cloud-environments) can run commands in a separate checkout while your computer sleeps. Supply instructions in chat and review the results and changed files there. The Enterprise plan requires a published environment. [Admin policy](https://learn.chatgpt.com/docs/enterprise/agent-security) can determine which actions need approval and who reviews them.

I checked the file directly without calling a model. At commit `4ae4b2464b`, line 1 reads `# The Way We Build`.

**Try it.** Add a unique word to the heading in a disposable local copy without committing. Repeat the request in fresh sessions. Expect the word locally and the original heading in a clean cloud checkout of that commit. Both answers can be correct.

For unattended work, can the cloud account read the intended commit without waiting for approval? Can you verify the quote against that revision and check for edits?
