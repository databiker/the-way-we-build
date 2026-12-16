# [Is a skill part of a harness?](https://github.com/databiker/the-way-we-build/issues/560)

## What Copilot CLI loads

GitHub Copilot CLI looks in directories such as `.github/skills/` for a file called `SKILL.md` inside each skill folder. It can match the description at the top of that file to your request. You can also ask for a skill by name. When [Copilot uses the skill](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills#using-agent-skills), the CLI adds the instructions to the model’s context and makes the accompanying files available.

To run a bundled script, the model can request a shell command. The CLI checks its [permission settings](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills#enabling-a-skill-to-run-a-script). The skill’s `allowed-tools` field can preapprove tools. Existing approvals can also let the shell run the command without another prompt.

In the sense used in [Chapter 2](../../02-what-the-machine-sees/README.md) and [Chapter 3](../../03-a-machine-that-can-act/README.md), the **harness** is the software coordinating those steps. A **skill** is a package of instructions and optional resources. We count an installed skill as part of the harness’s configuration. The code that finds it, loads it and checks permissions belongs to the harness itself.

## What ran in Bash

In Superpowers v7.1.0, [Dispatching Parallel Agents](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/dispatching-parallel-agents) contains only `SKILL.md`. Its instructions ask for separate agents. The application has to provide a way to start them.

The [debugging skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md#L108-L114) points to a [guide](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/root-cause-tracing.md#L97-L107) for finding which test creates an unwanted file or directory. We ran its example directly in Bash from `skills/systematic-debugging/` in the unmodified checkout.

```bash
bash ./find-polluter.sh '.git' 'src/**/*.test.ts'
```

The [script](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/find-polluter.sh#L21-L72) searches from the working directory. It printed `Found 0 test files`, then `✅ No polluter found - all tests clean!` and exited with status 0. The loop that runs tests never started.

## What to verify

Use [`copilot skill list --json`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#managing-skills-non-interactively) to check which copy the CLI found and whether it is enabled. For a particular run, look separately for the skill invocation, the shell command and its working directory.

If Copilot CLI ran the script in a real project, would it search the directory containing the tests? At a Git repository root, the example’s target `.git` already exists, so the [script skips every matching file](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/find-polluter.sh#L41-L46). Choose a target and confirm it’s absent before the run. Check how many test files the script found and how many tests the runner executed.
