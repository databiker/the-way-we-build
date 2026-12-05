# Watch the agent work

**Status:** Draft manuscript

The engineer found the current refrigerator drawing. Now we can look more closely at what happened between our question and the answer.

### 01.07 · Giving the model tools

The card pointed to an index. The index pointed to a drawing. The drawing supplied a dimension. In the story, the engineer walked to the drawer and brought the right record back to the desk.

In the software, each of those steps needs a way to happen. A **tool** gives the agent a capability such as searching files, reading their contents, applying an edit or running a command. The model requests an action with the inputs it needs; the software around the model invokes the permitted tool and returns its result. That software is often called the **harness**. [Tools and their results](https://code.visualstudio.com/docs/agents/concepts/tools)

Let's return to the question from the engineer's first morning: “Where does our team keep its tests?”

This time, picture a tiny practice project. A function in `names.py` joins a person's first and last name for display. A test in `test_names.py` checks one example. A test is a small piece of code that compares what the function actually produces with what we expect.

Here is `names.py`:

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

And here is the existing `test_names.py`:

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")
```

You do not need to learn Python to check the important part. The test supplies “Ada” and “Lovelace” and expects exactly “Ada Lovelace”. The command `python -m unittest -v` runs the tests from the practice folder and reports their names and results. Here, `python` means the project's Python 3 interpreter. [Python's test runner](https://docs.python.org/3/library/unittest.html#command-line-interface)

For now, follow this as a worked example on the page. Opening VS Code and trying the assignment yourself comes in the next section.

To answer our question, the agent can search the project for test files, then read `test_names.py`. The search result gives it a candidate path. Reading the file supplies the evidence for its answer. Pause there: can you point to the test yourself and identify its two inputs and expected name?

The same distinction matters when the agent makes a change. A sentence saying “I added a test” does not change a file. An editing tool applies the change. A sentence saying “the test passes” does not run it. A command tool starts the test runner and returns output we can inspect. VS Code's available tools depend on the selected harness and configuration; tools can also expose external services. [Tools available in VS Code](https://code.visualstudio.com/docs/agents/reference/tools-reference)

Being able to request a tool is separate from permission to execute that request. Depending on the session's permissions, some calls run automatically and others require approval. When an approval appears, inspect the proposed command and its target before allowing it. Approving a call does not give it access to files or network destinations that the environment blocks. [Approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals)

We can now explain how a record reaches the desk. The next question is what the agent does with the result.

### 01.08 · From model to agent

Suppose someone has a first name but no last name. What should our function display?

We give the agent a small assignment:

> Add one test for a person whose first name is Ada and whose last name is empty. The displayed name should be exactly “Ada” with no trailing space. Leave the function unchanged and run the test.

A trailing space is the invisible blank after the final letter. Our existing function always inserts a space between the two inputs. If the last name is empty, that space remains. The new test should expose that behavior.

An **agent** is the working system: a model, tools and software that coordinates their use toward a goal.

The agent has to connect several actions. It reads the function and the existing test, adds a test in the same style, then runs the tests. The output returns as information for its next decision. This repeated use of context, action and results is the **agent loop**: reason, act, observe and adapt. The harness coordinates it. [How the agent loop works](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

Here is one possible sequence for this example. It is a constructed walkthrough, not a transcript of a Copilot run. Tool names and the order of calls can differ.

| Action requested | Result to inspect | What it helps decide |
| --- | --- | --- |
| Search for test files. | A path to `test_names.py`. | Which file to read. |
| Read the test file and `names.py`. | The existing example and the function's space between inputs. | Where and how to add the new check. |
| Edit `test_names.py`. | A new test; `names.py` remains unchanged. | Whether the edit matches the request. |
| Run `python -m unittest -v`. | The old test passes; the new test fails. | Which difference to investigate. |
| Read the failure alongside the new test and function. | Actual output has an extra space. | Whether the test exposed the requested case and what to report. |

The added test belongs inside `DisplayNameTests`, alongside the existing test:

```python
    def test_empty_last_name(self):
        self.assertEqual(display_name("Ada", ""), "Ada")
```

Read it in ordinary language: call the function with first name “Ada” and an empty last name, then check that the result equals “Ada”. Python's `assertEqual` reports a failure if those values differ. [Checking an expected result](https://docs.python.org/3/library/unittest.html#basic-example)

For the function shown here, the important difference is:

| Input | Required output | Actual output |
| --- | --- | --- |
| First name `"Ada"`, last name `""` | `"Ada"` | `"Ada "` — a space follows the final letter. |

Running the displayed code locally gives the following excerpts. The file paths, timing and other runner details are omitted; this verifies the example's behavior, not a Copilot run:

```text
test_empty_last_name (test_names.DisplayNameTests.test_empty_last_name) ... FAIL
test_full_name (test_names.DisplayNameTests.test_full_name) ... ok
AssertionError: 'Ada ' != 'Ada'
FAILED (failures=1)
```

Point to the new test's name and the extra space in the actual result. Both tests ran, and the original one still passed.

What should happen next? A failure is a reason to inspect evidence. Perhaps the test expects the wrong thing. Perhaps the function does. An import error or a command that ran no tests would need a different investigation. Repeating the same command without learning anything does not resolve the question.

In this example, the test matches our stated requirement and the function produces an extra space. We asked the agent to leave the function unchanged. It should report that finding, name the failing test and provide the output. Fixing the function would require a further instruction. The useful result of this assignment is a test that exposes the problem.

If a run passes instead, check the edit before accepting it. Did the agent accidentally expect `"Ada "`? Did it change the function? Did the output name the new test? A passing result only helps when the test checks the requirement we actually gave. If the expectation includes the unwanted space, the next action is to correct the test and run it again. The function stays unchanged, and the revised result needs another check. That is adaptation within the same assignment.

Follow the sequence once more and point to one result that changes what the agent should do next. The failure narrows the investigation to the actual and expected names; the instruction to preserve the function sets the stopping point. You can trace that decision through the tool calls and their results. An agent can also stop because it needs permission, information or help; the loop does not guarantee eventual success. [Directing and reviewing agent work](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control)

Before accepting the handoff, ask for two pieces of evidence: the changed file and the test output. Check that the test supplies the intended inputs, compares the exact expected name, actually ran, and leaves the function untouched. A completion summary helps you find those records; your judgment comes from inspecting them.

Our engineer can now find information, change a file and use a result to decide what to do next. You have followed the work on paper. Next, we will open GitHub Copilot and give you the turn at the desk.

[Chapter overview](../README.md) · [Next section](../04-take-your-first-turn-with-github-copilot/manuscript.md)
