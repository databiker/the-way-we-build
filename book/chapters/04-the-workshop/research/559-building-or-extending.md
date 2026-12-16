# [Am I building or extending a harness?](https://github.com/databiker/the-way-we-build/issues/559)

When a model asks to read a file, the **harness** decides whether to run the tool, what result to send back and when to stop asking the model for another step. We can extend one part of this software while building another. Follow each decision to the code that makes it.

As of December 15, 2026, Anthropic’s documentation illustrates four ways to divide the work.

- **Configure a runtime.** In [Claude Code’s print mode](https://code.claude.com/docs/en/cli-reference), we set `--max-turns 3` and Claude Code counts the turns. One turn can include several tool calls, so this setting cannot guarantee at most three reads.
- **Extend the runtime.** A [`PreToolUse` hook](https://code.claude.com/docs/en/hooks#pretooluse-decision-control) lets us run a check before Claude Code executes a tool. We can inspect the requested path and return `deny`. We maintain the rule. Claude Code blocks that call and still manages the loop.
- **Compose runs.** The [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/agent-loop) is a software development kit that handles tool calls inside `query()`. If our program starts a fresh query after a turn limit, we’ve built an outer loop. We must limit retries across runs.
- **Build the tool loop.** Using the Claude Client SDK to call the [Messages API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) directly, we can stop on a failed read. To continue, our code must match each client tool request to a `tool_result` by ID, even on failure. The same SDK offers a tool runner that handles this exchange for us.

**Proposed check.** Replace the function that starts a run with a stand-in that always reports `error_max_turns`. Allow one retry and expect two starts followed by failure. Disable retries and expect one start. This isolates our restart policy. Counting reads inside each run requires a separate trace.
