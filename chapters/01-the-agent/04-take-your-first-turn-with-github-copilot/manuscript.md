# Take your first turn with GitHub Copilot

**Status:** Draft manuscript

You have watched the engineer find a file, add a test and inspect a failure. Now take the turn at the desk. By the end, you should be able to point to your request, the changed test and the output that tells you what happened.

### 01.09 · Meet GitHub Copilot

Open Visual Studio Code. This is the editor where you will see the practice files and work with GitHub Copilot. If it is not installed, use the [VS Code installation guide](https://code.visualstudio.com/docs/setup/setup-overview), then return here. From the Accounts menu, choose **Sign in to use GitHub Copilot** and follow the browser prompts. Use the account that has your Copilot access; organization policies can affect what is available. [Set up Copilot](https://code.visualstudio.com/docs/setup/copilot)

Our project uses Python 3, the program that will run the function and tests. VS Code alone does not install it. If you need Python, follow the installation steps for your operating system in the [Python setup guide](https://code.visualstudio.com/docs/python/python-tutorial#install-a-python-interpreter). This exercise uses only Python's standard library, so it needs no additional test package.

Create an empty folder named `name-practice-a` somewhere you can find it, such as your Documents folder. Choose **File > Open Folder** in VS Code and open that folder. Trust this practice folder if prompted. The **Explorer** lists your project files; selecting a filename opens its contents in the editor. [Open a project folder](https://code.visualstudio.com/docs/python/python-tutorial#start-vs-code-in-a-workspace-folder)

Use the Explorer's **New File** button to create `names.py`. Paste the same function we followed in the previous section, then save the file:

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

Create and save `test_names.py` beside it:

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")
```

Keep the indentation as shown. The two files should be directly inside the folder, rather than one inside another folder. You have a function and one existing test, exactly as in the earlier walkthrough.

Choose **Terminal > New Terminal**. The terminal is a place to type commands and read their output. Check that its prompt shows `name-practice-a` as the current folder, then use the commands for your operating system:

| System | Check Python | Run the tests |
| --- | --- | --- |
| Windows | `py -3 --version` | `py -3 -m unittest -v` |
| macOS or Linux | `python3 --version` | `python3 -m unittest -v` |

The version check should identify Python 3. If the command is missing, finish the Python installation and reopen the terminal before continuing. The `python -m unittest -v` command in the previous section meant this same operation using your project's Python 3 interpreter. [Verify Python](https://code.visualstudio.com/docs/python/python-tutorial#install-a-python-interpreter) · [Run unittest](https://docs.python.org/3/library/unittest.html#command-line-interface)

Look for `test_full_name`, `Ran 1 test` and `OK`. These show that the starting test ran successfully. If you see an import error, check the filenames, saved contents and current folder. If no tests ran, the starting point is not ready yet.

Before asking Copilot to change anything, use your computer's file manager to duplicate the folder as a sibling named `name-practice-b`. Keep both copies outside one another. Open B in a separate VS Code window with **File > New Window**, then **File > Open Folder**. Run its starting test too. Both windows should contain the original two files and report one passing test. Leave B untouched until its turn.

Return to A. Open the **Chat view** with **Toggle Chat** at the top of VS Code, then select **+** to start a new chat. For this local exercise, use the **Copilot** session target and the **Agent** agent, which can edit files and run commands. Keep the recommended model choice and **Manual permissions**; leave other controls at their defaults. The model picker sits in the chat input area. Note the model or routing option shown before you send anything. [Start an agent task](https://code.visualstudio.com/docs/agents/quickstart)

You now have three places to look: Chat holds the request and tool activity, the editor shows the files, and the terminal lets you run a check yourself. Copilot's command output can be inside an expandable tool call in Chat; it need not appear in the terminal you opened. [Inspect tool calls and results](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

### Your first assignment

The engineer is waiting for the next small job. Paste this request into A's new chat:

> Add one test for a person whose first name is Ada and whose last name is empty. The displayed name should be exactly “Ada” with no trailing space. Leave the function unchanged and run the test.

Start timing when you send it. If Copilot needs help finding the Python command, give it the working test command from the table and record that extra help. When an approval appears, inspect the proposed action and target before allowing it. Keep the assignment in this practice folder. The agent should need to read the files, edit the test and run it. [Review tool approvals](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

When it finishes, open its changed-file entry or change summary and inspect the edit. Then open `test_names.py` and `names.py` in the Explorer. The new test should supply `"Ada"` and `""` and compare the result directly with `"Ada"`. The existing test should remain, and the function should still match the two lines above. The change view helps you find the edit; the file contents tell you what is there. [Review agent changes](https://code.visualstudio.com/docs/agents/run/review-code-edits)

Expand the command call in Chat and read its output. Then save the files and run the same test command yourself in A's terminal. Look for the new test's name as well as the old one. With the required test added correctly, the old test passes and the new one fails: the function still produces `"Ada "`, with an unwanted space. A failure here is useful evidence. The assignment was to expose that behavior while preserving the function.

If everything passes, check whether the new expectation includes the unwanted space, the test removes it before comparing, the function changed, or the new test never ran. Ask Copilot to correct any departure from the request and rerun the tests. Record each correction and the time until you have checked the final files and output. Stop at the requested test; repairing the function would be another assignment.

#### Take the same turn again

In B's window, confirm the original files still match the starting code and its one test still passes. Start a new chat with **+**, using Copilot and Agent again. A new conversation clears the earlier discussion, but does not undo saved file changes; that is why we prepared B before starting A. Do not fork A's chat or paste its response into B. [New conversations and shared files](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions#start-a-new-or-related-conversation)

Change one available setting for a reason. If A used a named model with configurable thinking effort, keep that model and choose a different effort level using the arrow beside its name in the model picker. Otherwise, choose another available model option. Keep the other settings, starting files, prompt and test command the same. Settings and model access vary; if a model change also forces different settings, record the difference. [Model and effort controls](https://code.visualstudio.com/docs/agent-customization/language-models#configure-thinking-effort-and-context-size)

If A used Auto or another routing option, switching B to a named model compares two configurations. It does not establish which individual model is better: the automatic option can choose a model for the request. [Automatic selection and model comparisons](https://code.visualstudio.com/docs/agents/guides/choose-a-model#let-fusion-or-auto-choose)

Send the identical assignment. Inspect the edit, check the unchanged function and rerun the tests in B, just as you did in A. Record any extra help. If there is no alternative setting available, use the worked comparison below instead.

#### A worked second attempt

Here is a constructed second attempt for someone with only one available configuration, or someone following the exercise on the page. It is not an observed Copilot run. Suppose the added test is:

```python
    def test_empty_last_name(self):
        self.assertEqual(display_name("Ada", ""), "Ada ")
```

It belongs inside `DisplayNameTests`, after the original test. The function is unchanged. Running this version locally produces two passing tests. Would you accept it?

Look inside the final pair of quotation marks. The expectation includes a space after Ada. The test has accepted the behavior we wanted to expose. Correct that line to:

```python
        self.assertEqual(display_name("Ada", ""), "Ada")
```

Running the corrected version locally produces these excerpts; paths and timing are omitted:

```text
test_empty_last_name (test_names.DisplayNameTests.test_empty_last_name) ... FAIL
test_full_name (test_names.DisplayNameTests.test_full_name) ... ok
AssertionError: 'Ada ' != 'Ada'
FAILED (failures=1)
```

Compare this attempt with A, or with the walkthrough in the previous section. Which test actually checks the requested behavior? Which result gives you evidence of the trailing space? The displayed code and results were checked locally for the book. They supply a worked comparison of edits and outcomes, not measurements of model speed or credit use. If you try it yourself, use B and keep A's result for comparison.

#### Choose from what you observed

For two live runs, fill in a small record:

| Evidence | A | B |
| --- | --- | --- |
| VS Code version, model or routing choice, effort if shown | — | — |
| Exact inputs and expectation correct? | — | — |
| Original test and function unchanged? | — | — |
| Command used; tests named and results | — | — |
| Time until you checked a usable result | — | — |
| Extra prompts or help | — | — |
| AI credit use, if visible | — | — |

You can find the VS Code version under **Help > About** on Windows and Linux, or **Code > About Visual Studio Code** on macOS. Write “not shown” for unavailable usage information. If you used the constructed B, label it that way and leave its model, time and usage unmeasured. Do not treat its results as a second live configuration trial.

Correctness comes first. If both live runs gave you the right test and useful failure, compare their time, usage and need for help. If they produced identical results, say so. Finish: “For this task I would choose ___ because I observed ___.” With only one live configuration, keep that choice provisional until you can compare another. Two attempts are a starting observation, not a general ranking. [Choose from the results](https://code.visualstudio.com/docs/agents/guides/choose-a-model#decide-what-to-use-next)

You can now point to more than an agent's completion message. You can show the request, the added test, the unchanged function and the result you checked. Those are the records that support your judgment.

Here, everything fitted inside a small local folder. Next, a business leader asks about customer churn. Where does the customer data live, and what would we need to inspect before trusting an answer?

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

