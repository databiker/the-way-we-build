# Meet GitHub Copilot

**Guide ID:** 01.09

**Status:** Illustrated draft

Where do the model, context and tools meet when we work on actual files?

**GitHub Copilot** brings AI assistance into **Visual Studio Code**, usually shortened to **VS Code**: an application for opening, editing and running files. In an agent session, Copilot can use tools to read a project, change files and run commands. The model supplies the reasoning and proposed actions; the **harness**, the software coordinating the session, provides the workflow and tools around it. Copilot is the working system, rather than the name of one fixed model. [Copilot setup](https://code.visualstudio.com/docs/setup/copilot) · [Agent tools](https://code.visualstudio.com/docs/agents/run/tools)

![An illustrated VS Code workbench connects one name-practice folder to Chat with a read request and tool activity, Files containing names.py and test_names.py, and Your terminal with a command to run a check yourself.](01.09-meet-github-copilot.png)

The picture shows three places to keep in view around the same folder. It is a conceptual map, not the layout of the application.

**Chat** holds your request, the agent's responses and its tool activity. Expand a tool call to inspect what was requested and what came back. A message saying “I read the file” is weaker evidence than the actual read result. **Files**, opened in the editor, show what is saved in the project. A proposed change in a conversation and an actual saved edit are different things. [Inspect tool calls](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

**Your terminal** is a place to type a command and read its output. You can run a check yourself there. Copilot's own shell command and output are visible in Chat; they need not appear in the terminal you opened. The two routes can run the same check, but you should know whose action and which output you are looking at. [Agent shell commands](https://code.visualstudio.com/docs/agents/run/tools#run-terminal-commands)

The shared folder matters: the request, opened files and check must concern the same project. A convincing explanation of a different file does not investigate your problem.

<details>
<summary>Try a first turn: read the name-display example</summary>

This optional practice prepares the small example used in the later assignment. Here, ask Copilot to investigate without editing.

You need a current desktop VS Code, approved Copilot account access with available usage, and Python 3 installed separately. These commands were checked with Python 3.12; they use only Python's standard library. No Git repository, paid plan, extra package or Python extension is required for these terminal checks. Follow [Copilot setup](https://code.visualstudio.com/docs/setup/copilot) and [Python installation](https://code.visualstudio.com/docs/python/python-tutorial#install-a-python-interpreter) if needed. Account and organization policies affect available models and tools.

Create a disposable local folder called `name-practice`. In VS Code, choose **File > Open Folder** and open it. Trust this folder you created if asked. In the Explorer file list, create and save these two files beside each other.

`names.py` contains a function: a named piece of code that produces a result from its inputs.

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

`test_names.py` contains a test, a check comparing an actual result with an expected one.

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")
```

Choose **Terminal > New Terminal** and check that the current folder is `name-practice`. Use your system's commands:

| System | Check Python | Run the test |
| --- | --- | --- |
| Windows | `py -3 --version` | `py -3 -m unittest -v` |
| macOS/Linux | `python3 --version` | `python3 -m unittest -v` |

Expect one named test, `test_full_name`, and `OK`. If Python is unavailable, an import fails or zero tests run, stop and resolve that setup first. This passing test covers the full name only. [Python's test runner](https://docs.python.org/3/library/unittest.html#command-line-interface)

Open **Chat** with **Toggle Chat**, then select **+** for a new conversation. Choose session target **Copilot**, agent **Agent**, model **Auto** and **Manual permissions**, following the current [Chat-view quickstart](https://code.visualstudio.com/docs/agents/quickstart?agent-surface=chat-view). Keep this local folder open. If those choices are missing, check sign-in and organization access before continuing; labels can change with the installed version.

![Official VS Code documentation capture showing Copilot, Auto and Manual permissions around the chat input.](copilot-session-controls.png)

*Microsoft's quickstart capture, retrieved 2026-12-08. Use it to recognize Copilot, Auto and Manual permissions; it is not a capture of this exercise or an agent result.*

Send this request:

> Read names.py and test_names.py. Explain what display_name returns for Ada with an empty last name, and whether the existing test checks that case. Point to the relevant code. Do not edit files or install anything.

Watch for the file reads, then compare the answer with the files yourself. The join always adds `" "`, so an empty last name produces `"Ada "`, with a trailing space. The existing test supplies `"Lovelace"`; it does not check the empty case. These are known answers from reading this supplied code, not a reported Copilot response.

With Manual permissions, some calls can run automatically. If an approval appears, inspect the action and path; skip an edit, installation or action outside this task. The permission setting does not enforce your read-only prompt. Stop the turn if it starts changing files. [Permission controls](https://code.visualstudio.com/docs/agents/run/approvals#copilot-approvals)

Finish when you can find the read result, identify the relevant line and explain the test's coverage. Leave the two files unchanged for the later assignment. To reset, replace them with the starting versions above; a new chat does not undo edits. When finished with all practice, close and remove only your disposable folder.

</details>

You now have a place to ask, inspect and check. Next, [look closely at what an agent changed](../05-how-do-we-inspect-what-the-agent-changed/README.md); the final assignment will use this example to make and verify a small repair.

**Read the conversation. Inspect the files. Run your own check.**

[Topic overview](../README.md) · [Supporting research](research.md)
