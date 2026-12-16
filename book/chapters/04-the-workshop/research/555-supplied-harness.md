# [Does my coding agent already have a harness?](https://github.com/databiker/the-way-we-build/issues/555)

Yes. The provider supplies a **harness**, also called an agent runtime. It gives the **model** your instructions, relevant conversation history and a list of available tools. The model can ask to run a command. The harness checks permissions, sends an allowed command to a shell and includes the result in the next model request.

The **product** is the application you use. One product can offer several harnesses. In [VS Code](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses), selecting a Claude model in a Copilot session leaves Copilot in charge of tool calls. To compare two runs, record the model, the active harness and its permission settings.

The controls vary by runtime. As of December 15, 2026, the providers document these choices.

- In [GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), `--available-tools` limits which tools the model sees. `--deny-tool` forbids specified operations. We ran `copilot --help` on version 1.0.126 and found both options alongside `--model`. This confirms that the CLI offers separate controls. Enforcement needs a separate test.
- In [Claude Code](https://code.claude.com/docs/en/hooks), you can register a script to run before a tool call. If this `PreToolUse` hook exits with code `2`, Claude Code blocks the call.
- In [Codex CLI](https://learn.chatgpt.com/docs/agent-approvals-security), `--sandbox` limits what commands can change. `--ask-for-approval` controls when Codex can request permission.

**Proposed check.** Start two Codex CLI sessions in separate empty, writable directories on Linux. Keep the model and `--ask-for-approval never` fixed. Use `--sandbox workspace-write` in one and `--sandbox read-only` in the other. Ask each to run `touch probe`. Expect a new file in the first directory and a denied write in the second. Check both command records. If the model never requests the command, a missing file tells us nothing about enforcement.
