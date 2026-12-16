# [What is an agent scaffold?](https://github.com/databiker/the-way-we-build/issues/481)

An **agent scaffold** is the code and instructions around a model that let it carry out a task. The model proposes an action. The scaffold calls a tool, checks the result and assembles the next request. It can keep a plan and earlier results in memory, choosing which details the model sees as it revises the plan. The loop ends on submission or when a limit is reached.

[Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) also calls this an *agent harness*. An *evaluation harness* runs the agent on a suite of tasks and grades the outcomes. A *framework* supplies reusable patterns or code for building scaffolds. The terms overlap in research. METR calls ReAct a [framework in HCAST](https://metr.org/hcast.pdf#page=11) and its working implementation a [scaffold in a later study](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/). Repository scaffolding creates a project’s starter files and directories.

[Yang and colleagues (2024, Tables 1 and 3)](https://papers.nips.cc/paper_files/paper/2024/file/5a7c947568c1b1328ccc5230172e1e7c-Paper-Conference.pdf#page=6) tested GPT-4 Turbo (`gpt-4-1106-preview`) on 300 SWE-bench Lite issues. A simple loop ran shell commands and returned their output. The resulting patches passed all required tests on 11% of issues. SWE-agent added search summaries, a file viewer and an editor that reverted changes when a code checker flagged certain errors. Its patches passed on 18% of issues.

The researchers then varied one feature at a time. Disabling the editor’s check reduced the score to 15%. Showing search results one at a time yielded 12%, below the 15.7% achieved without a dedicated search tool.

Record the scaffold and budget alongside each model score. To isolate the editor’s effect, replay one edit on two copies of a Python file. Replace its sole line, `x = 0`, with `x = missing`. With checking enabled, expect an undefined name error (`F821`) and the original line on disk. With checking disabled, expect the edit to persist.
