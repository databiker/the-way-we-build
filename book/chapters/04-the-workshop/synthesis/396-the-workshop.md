# [What is a harness? Which parts come from the model, its provider, GitHub or me?](https://github.com/databiker/the-way-we-build/issues/396)

MAI Code 2 is a **language model**. It uses patterns learned in training to [predict the next piece of text](https://learn.microsoft.com/en-us/agent-framework/journey/llm-fundamentals). Those pieces can form the sentence “I read README.md.” They can also form a **tool request** naming a file and an operation. What opens the file?

The **harness** is the software between you, the model and the tools. It prepares each model request, checks permissions, runs allowed tools and brings the results back to the model. GitHub provides a coding agent through [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli). You type in a terminal window. The CLI [runs the loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop).

[Microsoft trained MAI Code 2](https://microsoft.ai/pdf/MAI-Code-2-And-MAI-Code-2-Flash-Model-Card.pdf). Microsoft also supplies [Azure AI Foundry](https://docs.github.com/en/copilot/reference/ai-models/model-hosting#microsoft-models), the service that runs this model in GitHub’s cloud account and returns its output. Because the CLI handles tool execution, [another compatible model such as Anthropic’s Claude](https://docs.github.com/en/copilot/reference/ai-models/supported-models) can request the same tools.

## Which README did it read?

In [shell check #445](../research/445-execution-environment.md), `head -n 1 README.md` returned `# The Way We Build` at the repository root and `# Chapter 3 · A machine that can act` inside Chapter 3. Both reads succeeded.

The MAI Code 2 session and tests below are hypothetical. Our [live Copilot audits](../record.md#checking-claims) used `gpt-6-luna`.

Imagine starting `copilot --available-tools='glob,view'` at the repository root on December 15, 2026. You’ve [offered two tools](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#tool-availability-values). `glob` finds filenames. `view` reads files. Check the folder with `/cwd` and select MAI Code 2 with `/model` if [your plan and administrator allow it](https://github.blog/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/). Otherwise choose another available model by name.

> Read the root README.md. Quote its first line exactly. If you can’t verify it, say so.

The CLI combines your words with [built-in instructions and tool descriptions](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management). A project file called [AGENTS.md](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) might add “Include the filename.” That instruction grants no access. [Copilot’s permission rules](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools) usually allow reads automatically. If prompted, check the filename and approve only that read. Your computer must also allow access. If access is denied, stop. That attempt returned no line.

```mermaid
sequenceDiagram
    participant Y as You
    participant C as Local CLI
    participant M as MAI Code 2 on Azure
    participant T as Local view tool
    Y->>C: Ask for line one
    C->>M: Question, instructions and tool descriptions
    M-->>C: Request view of README.md
    C->>C: Check permission
    C->>T: Open permitted file
    T-->>C: Book heading from README.md
    C->>M: Previous exchange plus returned line
    M-->>C: Answer without another tool request
    C-->>Y: Show the quoted heading
```

Here the tool opens the file on your computer. The CLI could send the line to Azure on the next call. With the prompt box empty, [press Ctrl+O](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#timeline-shortcuts-in-the-interactive-interface). Look for the correct path, a successful read and the returned line. Compare it with your copy. The model could guess the title without reading the file. For [tool output over 20 KiB](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management#managing-large-tool-output-for-copilot-cli), the model gets a preview and a path by default.

The timeline alone can’t reveal the full request, instruction order or physical server. [“Auto” delegates model choice](https://docs.github.com/en/copilot/concepts/models/auto-model-selection). To identify the model behind one reply, an engineer can record the `model` field in [the Copilot SDK’s live `assistant.usage` event](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/streaming-events#assistantusage) for that call.

## What caused the difference?

Use fresh sessions with the same CLI version, folder, prompt, instructions, permissions and reasoning effort. Leave files unattached. [Repeat each comparison](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) in a disposable copy. Give the root README a fresh random first line per pair. Keep it out of instructions and prompts.

1. **Keep MAI Code 2.** Compare both tools with `--available-tools=glob` alone. Which step disappears? The model loses the option to request `view`. If the answer still matches, check `AGENTS.md` for [a reference like `@README.md`](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions#referencing-other-files). That can supply the line automatically. Remove the reference and repeat.
2. **Restore both tools.** Compare MAI Code 2 with MAI Code 2 Flash. Substitute available models as needed. Confirm the CLI offers both the same tools. If one misquotes a successful read, inspect [the text sent to each in `result.content`](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/streaming-events#tool-execution-events). Count successful reads and exact quotes separately for each setup. Chance and unseen inputs limit claims about the model alone.

An engineer could [match each read to its result](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/streaming-events#tool-execution-events) by `toolCallId`. **Verify the quote only if the read succeeded at the intended path and the quote matches the returned line.** Test with `view` available and [`--deny-tool=read`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#tool-permission-patterns) set. Even a perfect guess should stay unverified.
