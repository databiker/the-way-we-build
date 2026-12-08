# Your first assignment

**Guide ID:** 01.10

**Status:** Illustrated draft

Can you carry a small job from a request to a result you have checked yourself?

Return to Ada's name. The little program should display `"Ada Lovelace"` when both names are present, and exactly `"Ada"` when the last name is empty. At the moment it adds an unwanted space after Ada. The quotation marks make the text boundaries visible: `"Ada "` and `"Ada"` are different results.

![A bounded name-display request leads through an inspected name-practice folder containing names.py and test_names.py to a learner's ledger with the known answers Ada and Ada Lovelace. Two empty boxes wait for the learner to run the checks.](01.10-first-assignment.png)

The note, folder and ledger belong to the same job. The note defines the goal; the two files hold the change and its tests; the ledger holds answers you can decide before the agent acts. Its boxes are empty because a proposed repair still needs checking. This is an illustrated explanation, not a record of a Copilot session.

Give Copilot this assignment:

> Investigate why display_name adds a trailing space when the last name is empty. Make a small fix in names.py, add a test for that case in test_names.py and run the tests. Preserve full-name behavior and the original full-name test. Keep the work inside these two files; do not add features or install packages. Explain the cause, the change and the checks you ran.

Watch the investigation. Which files did the agent read? What did the tool results show? Then inspect the edits: the function should handle the empty last name, and the new test should expect `"Ada"`, without a space. The original test must still expect `"Ada Lovelace"`. Changing an expected answer to accept the bug would lose the goal.

Finally, save the files and run the checks yourself. An agent's completion message is a useful lead, but it does not replace inspecting the files and verifying the result. Microsoft's own first-task walkthrough separates agent validation from the learner's review and independent check. [Verify the result yourself](https://code.visualstudio.com/docs/agents/quickstart#4-verify-the-result-yourself)

You can follow this example on the page, or try the optional practice below. It starts from the same two files as [Meet GitHub Copilot](../04-meet-github-copilot/README.md). No Git, data project or Fabric access is needed.

<details>
<summary>Try the assignment in VS Code</summary>

You need current desktop VS Code, approved Copilot account access with available usage, and a separately installed Python 3 interpreter. The local example was checked with Python 3.12.16 on Linux; it uses only Python's standard library. The Windows and macOS commands below follow the official setup guidance; they were not executed on those systems for this guide. No additional package or Python extension is needed for these terminal commands. If setup is missing, follow [Copilot setup](https://code.visualstudio.com/docs/setup/copilot) and [Python installation](https://code.visualstudio.com/docs/python/python-tutorial#install-a-python-interpreter) first.

Create a disposable local folder called `name-practice` and open it with **File > Open Folder**. Trust this folder you created if asked. If you already used the earlier example, first replace its two files with the starting versions below. This ensures you are repairing the bug rather than starting with an earlier solution.

In the Explorer file list, create and save `names.py`. A function is a named piece of code that produces a result from its inputs. Here both inputs are text; the first name is present, and the last name may be empty.

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

Beside it, create and save `test_names.py`. A test compares an actual result with an expected one. This starting test covers the full name only.

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")
```

Choose **Terminal > New Terminal**. Check that its current folder is `name-practice`, then use your system's commands:

| System | Check Python | Run tests |
| --- | --- | --- |
| Windows | `py -3 --version` | `py -3 -m unittest -v` |
| macOS/Linux | `python3 --version` | `python3 -m unittest -v` |

Expect one named test, `test_full_name`, and `OK`. That is the baseline, not proof that the empty-name case works. If Python is missing, an import fails or zero tests run, stop and resolve setup first. [Python's command-line test runner](https://docs.python.org/3.12/library/unittest.html#command-line-interface)

Open **Chat**, start a new conversation with **+**, and choose session target **Copilot**, agent **Agent**, model **Auto** and **Manual permissions**. Keep `name-practice` open. These are the current [Chat-view quickstart settings](https://code.visualstudio.com/docs/agents/quickstart?agent-surface=chat-view); return to [Meet GitHub Copilot](../04-meet-github-copilot/README.md) for the supporting control capture. If a choice is missing, check account and organization access before proceeding.

Send the assignment above. Expand tool activity in Chat to see file reads and command results. Review requested actions and paths before approving them; choose **Allow Once** for an appropriate call. Skip installations or actions outside the two-file task. Manual permissions can still allow some actions automatically, including project file edits; it does not mean every call prompts. [Inspect tool calls](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results) · [Permission controls](https://code.visualstudio.com/docs/agents/run/approvals#copilot-approvals)

After the agent finishes, open both files. Read the changed lines and the expected answers in the tests. The agent should have retained `test_full_name` and added a check of `display_name("Ada", "")` against `"Ada"`. The exact new test name may differ. Save the files and run the test command yourself. Expect at least those two named cases and `OK`; read which tests ran, not just the final word.

Now make an independent check using answers supplied here, outside the agent-written tests. Create a third file, `check_names.py`, only after the agent turn has ended. Do not ask the agent to change its expected answers.

```python
from names import display_name

cases = [
    ("Ada", "", "Ada"),
    ("Ada", "Lovelace", "Ada Lovelace"),
    ("Grace", "", "Grace"),
    ("Grace", "Hopper", "Grace Hopper"),
]
failures = 0
for first, last, expected in cases:
    actual = display_name(first, last)
    print(f"{first!r}, {last!r}: expected {expected!r}; got {actual!r}")
    if actual != expected:
        failures += 1
if failures:
    raise SystemExit(f"FAIL: {failures} known-answer mismatch(es)")
print("PASS: all 4 known answers match")
```

Run `py -3 check_names.py` on Windows, or `python3 check_names.py` on macOS/Linux. The quotes in each output line reveal an unwanted space. The expectations are literal names, chosen independently of the repair; Grace also catches a repair that simply returns Ada for every empty last name.

| Inputs | Expected exact text |
| --- | --- |
| `"Ada"`, `""` | `"Ada"` |
| `"Ada"`, `"Lovelace"` | `"Ada Lovelace"` |
| `"Grace"`, `""` | `"Grace"` |
| `"Grace"`, `"Hopper"` | `"Grace Hopper"` |

Expect all four actual results to match that table, followed by `PASS: all 4 known answers match`. On the untouched starting function, the two empty-last-name cases fail. That contrast helps show the check can detect the defect. Passing these examples establishes those cases, not every possible name format. Whitespace cleanup, missing first names and other input types are outside this assignment.

If a check fails, report the actual and expected text and ask for a focused correction within `names.py` and `test_names.py`. Keep `check_names.py` unchanged, then rerun both commands. Use the [feedback guide](../07-how-do-we-give-feedback-without-losing-the-goal/README.md) if you need a model for that follow-up. If the agent starts an unwanted action, select **Stop** before continuing; stopping does not undo completed actions. Stop and ask for help if the command, file paths or output remain unclear. [Stop or revise](https://code.visualstudio.com/docs/agents/quickstart#stop-revise-or-undo-the-work)

Finish when you can explain the cause, point to the repair and retained test, and show your own passing test output and four matching known answers. To reset, stop any running turn, replace `names.py` and `test_names.py` with the starting versions above, and remove your `check_names.py`. The baseline should again show one passing full-name test while the original bug is present. A new chat does not reset files. When all practice is finished, close and remove only your disposable `name-practice` folder.

</details>

One small repair you can read is:

```python
def display_name(first_name, last_name):
    if last_name == "":
        return first_name
    return first_name + " " + last_name
```

When the last name is empty, return the first name directly. Otherwise, keep the original join. A new test inside `DisplayNameTests`, beside the original, could be:

```python
    def test_empty_last_name(self):
        self.assertEqual(display_name("Ada", ""), "Ada")
```

This is a reference repair, not a reported Copilot response. Its starting case, added test, four known answers and reset were executed locally with Python; a live Copilot turn and desktop interface trial were not performed for this guide.

What did the agent actually read? What changed? What evidence did you use to decide it worked? Share one thing you learned. If you only followed the page, answer from the supplied code and say which actions you would still need to perform.

If model choice interests you, optionally repeat from a fresh copy of the starting folder and a new conversation, changing one available model or effort setting. Compare inspected changes and checked results. One small comparison is an observation about this task.

**You can now connect a request, an agent's actions and a result you checked yourself.**

Our first assignment fitted inside a small folder. In [The Work](../../../02-the-work/README.md), the setting grows: how do we turn source data into an analytical experience someone can trust?

[Topic overview](../README.md) · [Supporting research](research.md)
