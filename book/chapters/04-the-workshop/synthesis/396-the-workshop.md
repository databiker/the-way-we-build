# [What is a harness? Which parts come from the model, its provider, GitHub or me?](https://github.com/databiker/the-way-we-build/issues/396)

*Is the harness a layer between me and the model? Is GitHub a coding agent provider? Where do instructions and the power to act come from?*

The **model** generates a reply or a request to use a tool. GitHub provides a coding agent through [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli). Its **harness** is the software between us and the model that [runs the loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop). It prepares the request, checks whether a proposed action can go ahead and brings the result back. That division lets GitHub offer several models in one application.

## One possible round trip

Suppose we open this book’s repository on a Linux laptop and ask “What’s the book title? Quote the first line of `README.md`.” This hypothetical example follows GitHub’s documentation, checked on 15 December 2026. We made no live Copilot model call.

1. On [Copilot Business](https://github.com/github/docs/blob/0fa72a9c34602ee5c989d42b661b57ecfe276f3d/data/tables/copilot/model-supported-plans.yml#L183-L195), our organization can [restrict model access](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models). We use [`/model`](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model) to select [Grok 4.5](https://github.com/github/docs/blob/0fa72a9c34602ee5c989d42b661b57ecfe276f3d/data/tables/copilot/model-supported-clients.yml#L251-L262) from GitHub’s catalog.
2. The CLI combines our question with [built-in instructions and tool descriptions](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management). A project author can supply a [skill](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) that says to quote headings exactly. Invoking it adds those instructions. Its `allowed-tools` field can also preapprove a tool.
3. GitHub operates the [Copilot API](https://docs.github.com/en/copilot/concepts/models/bring-your-own-key) that receives our request. [xAI supplies Grok](https://docs.github.com/en/copilot/reference/ai-models/supported-models) and [runs it on xAI infrastructure](https://docs.github.com/en/copilot/reference/ai-models/model-hosting#xai-models) to generate the response.
4. Grok might request `head -n 1 README.md` through [`bash`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#shell-tools). We can [choose which tools the model sees and separately allow or deny calls](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools). The CLI may allow this read automatically. With [local sandboxing](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/understanding-local-sandboxing) enabled, the laptop’s operating system still enforces file access.
5. In the [repository root](https://github.com/databiker/the-way-we-build/blob/7e61a136dad369d6884774f349de34742f605ab7/README.md#L1), the command would return `# The Way We Build`. The CLI could pass that line to Grok on the next call and show us its answer. The local shell record cannot identify the server that answered.

## What would justify trusting the answer?

In the [execution environment check](../research/445-execution-environment.md), the identical command inside Chapter 3 returned the chapter heading. In the [skill check](../research/560-skill-and-harness.md), a [debugging script](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/find-polluter.sh#L21-L72) reported clean tests after finding zero test files. Both were shell observations.

**Before crediting a model with a better answer, check whether both runs examined the same evidence.** Switching models can change which tool carries out a skill’s instructions. Starting in another directory can change what that tool finds.

Repeat the title question in fresh sessions with the same CLI version, instructions, permissions, revision and starting directory. Record the tool requested, approval decision, actual path, result and answer.

- **Keep Grok 4.5 fixed.** Compare `--available-tools=view` with [`--available-tools='view,bash'`](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools#examples). Adding the shell makes another route possible. A correct title in both runs leaves open which route each took.
- **Keep the tools fixed.** Offer only [`view`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#file-operation-tools) to Grok 4.5 and Grok 4.7. Verify both can read the same file with it. A switch can change which editing tools the CLI offers. If the effective tools differ, repeat with a shared set. Only then look for consistent differences in how the models use identical results.

**What evidence reached the next model call?** This is the biggest open question. [`/context`](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) shows space used. Neither those counts nor a correct answer reveals the complete request. If the agent reported clean tests, did the model see the zero count? Comparing the original output with the text supplied on the next call could distinguish missing evidence from evidence overlooked.

The [note on switching models](../research/557-switching-models.md) and the skill check cite different sections of the same Copilot CLI command reference. We count it once.
