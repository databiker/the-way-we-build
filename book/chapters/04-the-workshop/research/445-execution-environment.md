# [What is an agent's execution environment?](https://github.com/databiker/the-way-we-build/issues/445)

[Chapter 3](../../03-a-machine-that-can-act/README.md#what-actually-opens-the-file) followed a request to the program that opened a file. Which copy could that program change?

A tool’s **execution environment** is where it runs and what it can use. For a local shell command that includes the working directory, files, runtime, installed dependencies and network connections available to the account running it. The model’s [context window](../../02-what-the-machine-sees/README.md#would-a-larger-window-help) limits how much information it can handle at once. A file can be readable before the model has seen a word of it.

## What GitHub documents

GitHub Copilot CLI’s harness [selects the tools it offers and checks permission to use them](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools). Even an approved command can hit a filesystem restriction.

With local sandboxing enabled, the CLI combines saved configuration, managed rules and automatic grants for the current directory and command. The [operating system enforces the resulting filesystem policy](https://github.com/github/docs/blob/0fa72a9c34602ee5c989d42b661b57ecfe276f3d/content/copilot/concepts/security-governance-and-network-settings/understanding-local-sandboxing.md#L26-L36) for sandboxed shell processes. The CLI checks built-in file edits itself. A remote tool server runs on another machine, beyond this local filesystem policy.

## What we observed

In an ordinary shell at [revision 7e61a13](https://github.com/databiker/the-way-we-build/tree/7e61a136dad369d6884774f349de34742f605ab7), we ran the same command twice from different directories.

```sh
head -n 1 README.md
(cd book/chapters/03-a-machine-that-can-act && head -n 1 README.md)
```

```text
# The Way We Build
# Chapter 3 · A machine that can act
```

Both reads succeeded. If we asked for the title of the book, the second command would give us the title of a chapter. We ran these commands directly because Copilot CLI was unavailable.

## What to verify

To repeat a build, record the starting directory alongside the revision, runtime and dependency versions. Check which paths the build can write.

Start a [`copilot --sandbox` session](https://docs.github.com/en/copilot/how-tos/cloud-and-local-sandboxes/using-local-sandboxing) in each directory. Compare `/sandbox status` and `/sandbox policy`, including network access and the [account used by sandboxed `gh` commands](https://github.com/github/copilot-cli/releases/tag/v1.0.115).

Under the [documented defaults](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/understanding-local-sandboxing#git-repositories), we expect the root README to be writable from the root and read-only from Chapter 3. Git metadata remains writable in both. Does the effective policy match that prediction? A policy report alone cannot establish whether an edit succeeded.
