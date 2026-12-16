# [What happens when I switch models in a coding agent?](https://github.com/databiker/the-way-we-build/issues/557)

In a local GitHub Copilot CLI session, choose a different named model with [`/model`](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model). If a turn is underway, it finishes first. The next turn uses the new **inference model**, the component that generates an answer or requests a tool. The choice stays with this session, even when you resume it.

The CLI remains the **harness**, the software that assembles the input and [checks permissions for tool calls](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview). The **session target**, where the work runs, remains your local workspace. A separate command, [`/delegate`](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/delegate-tasks-to-cca), hands a task to a cloud agent that works on a branch and opens a draft pull request.

## What GitHub documents

- The [CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#file-operation-tools) lists two ways to change a file. Some models use `apply_patch`. Others use `edit` for string replacements and `create` for new files.
- The [context window](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) limits how much fits in a request. Its size varies by model. Instructions and tool definitions take space alongside messages and results. When Copilot compresses a long conversation, a summary can omit the exact output of an earlier command.
- The conversation can continue even though the new model [has to process the context again](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage#4-preserve-the-cache). The previous model’s cached work cannot be reused.
- Version matters. [CLI 1.0.126](https://github.com/github/copilot-cli/releases/tag/v1.0.126) changed what happens when you switch back to your default model. Copilot now keeps its saved reasoning effort and context window.

## What we can check

Suppose the second model fixes a failing test faster. It may already have the first model’s diagnosis. To compare performance, repeat the task in fresh sessions on identical checkouts. Record the CLI version, model, effort, elapsed time and test result.

To check continuity, ask the first model to read a file containing a unique test identifier and reply only “Ready.” Compare [`/session info`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#slash-commands-in-the-interactive-interface) and `/context` before and after the switch. Look for the same session and a different model. Ask for the identifier without another read. Inspect the tool activity and any `/session checkpoints`.

Did the second model receive the original tool result or a summary? A correct identifier alone leaves that question open.
