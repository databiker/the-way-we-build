# Your first assignment

**Guide ID:** 01.10

**Status:** Draft manuscript

Let's return to Ada's name. With a first and last name, the small program displays “Ada Lovelace.” With only a first name, it should display exactly “Ada,” without an extra space.

Give Copilot this assignment:

> Investigate why display_name adds a trailing space when the last name is empty. Make a small fix, add a test for that case and run the tests. Preserve the existing full-name behavior.

Watch the agent investigate before changing anything. Open the changed files and the test output. A **test** is a small check comparing the program's actual result with an expected result. Here we know what to expect without being Python experts.

If you want to try the assignment, the panel below supplies the small project. You can also follow the example on the page.

<details>
<summary>Try it in VS Code</summary>

Use a disposable local folder named name-practice. You need VS Code, Copilot access and Python 3; Python is installed separately from the editor. Follow the [Python setup guide](https://code.visualstudio.com/docs/python/python-tutorial#install-a-python-interpreter) if needed.

Open the folder with File > Open Folder. In the Explorer, create and save names.py:

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

Beside it, create test_names.py:

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")
```

Choose Terminal > New Terminal and check that it opens in name-practice. Run the command for your system:

| System | Check Python | Run tests |
| --- | --- | --- |
| Windows | py -3 --version | py -3 -m unittest -v |
| macOS/Linux | python3 --version | python3 -m unittest -v |

Expect one named test and OK. If Python is unavailable or no test runs, resolve that setup before continuing. No additional test package is needed. [Python's test runner](https://docs.python.org/3/library/unittest.html#command-line-interface)

Open Chat, start a new conversation and choose Copilot and Agent, with the recommended model and Manual permissions. Send the assignment above. Inspect each requested approval and keep actions inside this practice folder. [Start an agent task](https://code.visualstudio.com/docs/agents/quickstart)

After the change, inspect the new test: it should pass "Ada" and an empty last name and expect exactly "Ada". The original full-name test must remain. Expand the tool output in Chat, then save the files and run the tests yourself from the terminal. Both named tests should run and pass. A completion message alone is insufficient.

If a test fails, inspect the actual and expected result before asking for a correction. Stop and ask for help if the files, command or result are unclear. You can reset by replacing these two files with the supplied starting versions; remove only the disposable folder when finished.

</details>

Here is a small repair you can inspect on the page. The return line could become:

```python
    if last_name == "":
        return first_name
    return first_name + " " + last_name
```

When the last name is empty, return the first name. Otherwise, keep the original join. A new test could check:

```python
    def test_empty_last_name(self):
        self.assertEqual(display_name("Ada", ""), "Ada")
```

The test belongs inside DisplayNameTests beside the original one. This is an illustrative repair, not a reported Copilot run.

What did you see the agent read? What changed? How did you check it? Share one thing you learned.

If you're curious about model choice, repeat from an untouched copy of the starting folder in a fresh conversation, change one available model or effort setting and compare the checked results. A new chat alone does not undo file changes. One comparison is an observation about this task.

**You can now connect a request, an agent's actions and a result you checked yourself.**

Our first assignment fitted inside a small folder. Next, a business leader asks about customer churn. Where does the data needed to answer that question live?

[Topic overview](README.md) · [Supporting research](research/01.09-take-your-first-turn-with-github-copilot.md)
