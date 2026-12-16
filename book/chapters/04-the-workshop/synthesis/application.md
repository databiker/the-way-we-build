# What gives a session a new ability?

A [language model](../research/556-model-and-harness.md) predicts what comes next. Its reply can be a request to read a file. To give an existing GitHub Copilot session in VS Code a missing capability, open [Agent Customizations and select Tools](https://code.visualstudio.com/docs/agents/run/tools). Enable the optional tool you need. This can change the tools for other Copilot sessions on the same host. [Approval rules](https://code.visualstudio.com/docs/agents/run/approvals) govern whether a particular call needs your consent. Your organization can restrict what you may approve.

GitHub supplies [Copilot](../research/433-copilot.md), a coding assistant with a [built-in harness](../research/555-supplied-harness.md). This [software coordinates each turn](../research/554-agent-harness.md). It combines your question with [project instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions), relevant history and descriptions of available tools. A service runs the model on that input. If the model requests a read, the harness checks permissions. If allowed, the tool tries to read the file. The harness feeds the result back to the model for its next decision.

[Choosing Anthropic’s Claude in Copilot for VS Code](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) leaves Copilot in charge of that loop. [GitHub lists several hosts for Claude](https://docs.github.com/en/copilot/reference/ai-models/model-hosting). The model name alone cannot identify which one served your request.

## What to hold fixed

In the [Copilot desktop app](../research/423-opening-the-app.md), check [Environment and Workspace](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions). Even [preset choices](../research/435-existing-settings.md) determine where work runs and [which copy a tool can reach](../research/397-choosing-a-product.md). A local edit can be missing from a separate copy.

In Copilot CLI, [switching models](../research/557-switching-models.md) with [`/model`](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model) preserves the session. [GitHub’s CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) says some models use `apply_patch` where others use `edit` and `create`. A better edit after switching could reflect the tools or the earlier diagnosis.

Three notes cite that same CLI reference. A separate [2024 study of SWE-agent, Table 3](https://arxiv.org/pdf/2405.15793v3#page=6) measured how tools affected results. With GPT-4 Turbo fixed, SWE-agent resolved 18% of 300 SWE-bench Lite tasks with an editor check and 15% without it.

**Try a controlled read.** Put a fresh random word inside `probe.txt`. Keep the folder, model and read permissions fixed across two new CLI sessions. Start one with `--available-tools=glob` and the other with `--available-tools=view`. Ask each to find `probe.txt` and quote its contents. Expect the first tool to find a filename and the second to return the word. Check the recorded call and result. Without a call, permissions remain untested. To compare models, repeat with only `view` available to each.

Product documentation checked December 15, 2026.
