# How do we inspect what the agent changed?

**Guide ID:** 01.36

**Status:** Illustrated draft

The agent says, “Fixed!” What, exactly, did it change?

Open the resulting files and compare them with the version from before the task. A **diff** is a comparison that shows what was added, removed or changed. Use the agent's explanation to find your way into the work, then read the change yourself.

![An illustrated request card asks for no extra space when the last name is empty while preserving full names. A file inventory marks names.py changed and test_names.py unchanged. Before and after paper slips show two added lines for the empty-name case above the unchanged return line. An agent's Fixed claim is separate from the file evidence.](01.36-inspect-changes.png)

This is a constructed example of a proposed edit, not a recorded Copilot turn. The picture shows the body of `display_name`, a small function that takes a first name and a last name and returns the name to display. The request is to remove the extra space when the last name is empty, while keeping full names.

Start with **which files changed**. Here, `names.py` changed; `test_names.py`, the file containing checks, did not. On a real task, look for unexpected files, additions and deletions too. The task's short summary may omit something you need to inspect.

Now follow **the actual lines**. Before, the function always joined the first name, a space and the last name. After, two lines have been added: if the last name is exactly empty, return just the first name. Otherwise, execution reaches the original joining line. The word `return` means “send this result back”; `""` means an empty string of text. The indentation places the first return inside the new condition. [Python's conditional statement](https://docs.python.org/3/reference/compound_stmts.html#the-if-statement)

Finally, connect the change to **the request and what remains**. The unchanged joining line is relevant because full names must still work. The unchanged test file tells us no new check was added there. We can describe this candidate's intended behavior, but reading it does not demonstrate that the requested cases have been run successfully.

In VS Code's editor window with the Copilot harness, open a file from Chat's changed-files list to review its highlighted edits. The Up and Down controls move between changes. Pending edits can already be saved to disk; **Keep** clears their pending-review state. It does not run a check or make a Git commit. Review controls vary by session type and settings. [Review pending edits](https://code.visualstudio.com/docs/agents/run/review-code-edits#review-pending-edits-with-the-working-set)

That list covers supported editing tools, so it is not a complete record of every possible write. Files changed through a terminal command or another tool may need separate inspection. Compare the actual folder with your known starting version as well as reading the conversation. Formal review with Git, which records file history, comes later. [Review scope and limits](https://code.visualstudio.com/docs/agents/run/review-code-edits#choose-your-review-approach)

<details>
<summary>Try the comparison without running an agent</summary>

This optional practice lets you inspect the same proposed edit. You need a current desktop VS Code and permission to create a disposable local folder. These are editor steps checked against Microsoft's documentation on 2026-12-08. No Python runtime, Copilot account, extension or Git repository is needed; you will read the files without running them.

Create and open a new folder called `inspect-practice`. In the Explorer file list, create `before.py` and save this starting version:

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

Create `after.py` beside it and save this proposed version:

```python
def display_name(first_name, last_name):
    if last_name == "":
        return first_name
    return first_name + " " + last_name
```

Save each file with Ctrl+S on Windows/Linux or Cmd+S on macOS. In Explorer, right-click `before.py` and choose **Select for Compare**. Right-click `after.py` and choose **Compare with Selected**. Read the file names in the comparison so you know which is the starting version. [VS Code file comparison](https://code.visualstudio.com/docs/editing/codebasics#_compare-files)

Find the two added lines and the joining line that stayed. Explain which condition reaches each return. Expect two additions and no removed lines; the function's first and last lines are unchanged. If you see another difference, stop and compare your saved files with the supplied versions. If the menu labels differ, use the linked documentation for your installed editor before continuing.

Finish when you can point to the changed lines and explain how they relate to the request. No test has run in this exercise. To reset, replace both files with the supplied versions. When finished, close the folder and remove only `inspect-practice`; leave your earlier `name-practice` folder available for the later assignment.

</details>

If you cannot explain a changed line, keep the uncertainty visible before proceeding. Next, [check whether the result is correct](../06-how-do-we-know-the-result-is-correct/README.md) using expected behavior and evidence from running checks.

**Read the change. Then check the result.**

[Topic overview](../README.md) · [Supporting research](research.md)
