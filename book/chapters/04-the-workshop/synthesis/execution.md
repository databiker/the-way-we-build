# How a successful read can miss the right file

Ask for this book’s title. An approved command can read `README.md` successfully and return a chapter title. A shell command looks for that filename in its working directory. Change directories and the same command may open another file.

The model predicts what comes next, including requests to use tools. The [harness](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) is the software that prepares the model’s input, checks permission, sends the request to a tool and passes the result back.

## Which settings took effect?

In VS Code’s Copilot harness, the body of a selected [custom agent file](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) supplies instructions. Its header can list tools to offer the model. The editor accepts `strict-tools-list`, a request to exclude unlisted defaults. VS Code drops it during conversion for Copilot. In [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools), `--available-tools=bash` offers a shell. Separately, `--deny-tool='shell(git status)'` blocks `git status`.

The [GitHub Agentic Workflows v1.4.13 reference](https://github.com/github/gh-aw/blob/v1.4.13/docs/src/content/docs/reference/imports.md#L384-L393) says the first import wins when two files use the same tool server name. The [compiler](https://github.com/github/gh-aw/blob/v1.4.13/pkg/workflow/compiler_orchestrator_tools.go#L338-L381) overwrites earlier entries. In [our check](../research/375-imported-settings.md#which-server-url-reached-the-lock-file), the last direct import supplied the URL for `sample` in both orders. Check the address in `.lock.yml` before running the workflow.

## Where did the work happen?

In the [GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions), **This computer** can use a separate working copy. **Cloud** uses a [clone hosted by GitHub](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes). Even with local tools you can select a [remotely hosted model](https://docs.github.com/en/copilot/how-tos/github-copilot-app/add-llm-models).

A model service uses an [inference engine](https://docs.vllm.ai/en/v0.10.2/design/arch_overview.html) that runs the trained model to generate text. In [vLLM’s offline example](https://docs.vllm.ai/en/stable/examples/tool_calling/chat_with_tools_offline/), the surrounding script reads the generated request, calls a function and supplies the result to the next model call. Identifying the engine serving a particular Copilot request would require separate evidence.

**Try the shell check.** Run `head -n 1 README.md` from the repository root and again from the Chapter 3 directory. With files matching [revision 7e61a13](https://github.com/databiker/the-way-we-build/tree/7e61a136dad369d6884774f349de34742f605ab7), we saw “The Way We Build” and “Chapter 3 · A machine that can act”. Using the root file’s absolute path gave the book title both times. Record the working copy, revision and resolved path to repeat the read.

**Seven research notes · Sources checked December 15, 2026**

[Agent files](../research/443-agent-definition.md) · [Configuration](../research/444-agent-configuration.md) · [Imports](../research/375-imported-settings.md) · [Working copies](../research/417-where-work-runs.md) · [Shell test](../research/445-execution-environment.md) · [Model serving](../research/563-serving-infrastructure.md) · [Inference](../research/564-inference-engine.md)
