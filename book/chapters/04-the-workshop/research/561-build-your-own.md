# [When should I build my own harness?](https://github.com/databiker/the-way-we-build/issues/561)

A harness runs the loop around a model. It assembles each request, checks proposed actions, runs permitted tools and feeds results back until the work ends. Build your own loop when a requirement depends on a decision you cannot control or verify in a simpler setup, or when a measured gain justifies maintaining it.

Anthropic documents three choices as of December 15, 2026.

- **Configure a coding agent** if its controls suffice. A Claude Code [`PreToolUse` hook](https://code.claude.com/docs/en/hooks) can inspect an action and deny it before execution.
- **Embed the agent** when your application needs to manage sessions or collect events. Anthropic’s software development kit, the [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), exposes hooks and permissions while retaining Claude Code’s loop.
- **Write the loop** if you need to assemble every outgoing request yourself. With the [Messages API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls), your code matches each client `tool_result` to its `tool_use` ID. You also own retries, permission checks and compatibility tests.

Try a smaller change first. [SWE-agent’s authors](https://arxiv.org/html/2405.15793v3) tested GPT-4 Turbo on 300 SWE-bench Lite issues. The agent resolved 18% when its editor rejected edits that triggered certain errors and explained why, versus 15% without that check. This comparison leaves the benefit of replacing the loop unknown.

**Proposed check.** If tool output must be redacted, put a harmless marker in a sensitive field alongside a test failure. Capture the next model request at a local test endpoint. Expect the failure details to survive and the marker to disappear. A clean final answer proves neither. Among designs that pass, repeat representative fixes with the same model and budget. Compare test results, elapsed time and cost per verified fix. Keep the simplest design that meets your targets.
