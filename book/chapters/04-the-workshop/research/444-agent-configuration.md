# [What is agent configuration?](https://github.com/databiker/the-way-we-build/issues/444)

Agent configuration consists of settings for the harness, the program that runs an agent. The harness interprets those settings when choosing a model, assembling a request and deciding whether to execute a tool call. The instructions and tool descriptions the model receives form part of its context. Some settings change that context. Others can block a call without the harness ever quoting the rule to the model.

Consider these [GitHub Copilot CLI options](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), documented as of December 15, 2026.

```sh
copilot --model=auto --log-level=error --no-custom-instructions \
  --available-tools=bash --deny-tool='shell(git status)'
```

Copilot chooses the model automatically, logs errors and skips automatic loading of repository instructions. Its [tool controls](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools) offer Bash to the model while denying the specific command `git status`. In [Claude Code](https://code.claude.com/docs/en/cli-reference), a single option can affect either decision. `--disallowedTools Bash` removes Bash from context. `--disallowedTools 'Bash(git status)'` leaves Bash available and blocks the matching call.

In Copilot CLI 1.0.126, I ran `copilot instruction list --json` with and without `--no-custom-instructions`. Both runs listed `.github/copilot-instructions.md`. Neither called a model. The listing proves discovery alone. Before rewriting an instruction the agent seems to ignore, check whether the harness sent it.

**Proposed check.** Put a unique phrase in that file in a trusted test repository. Replace `auto` with a fixed [local model](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-llm-models). Send the same prompt in two fresh sessions, varying only `--no-custom-instructions`. Compare the first requests at the model server. Expect Bash in both and the phrase only when loading is enabled.
