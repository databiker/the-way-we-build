# How do we know the result is correct?

**Guide ID:** 01.37

**Status:** Illustrated draft

“The test passed” sounds reassuring. Did it check the thing we asked to change?

Start with the request, before trusting the proposed repair. In our name-display example, an empty last name should produce exactly `"Ada"`, with no extra space. A full name should still produce `"Ada Lovelace"`. We can choose these **expected results** from the request without asking the program what the answers should be.

![An illustrated ledger compares expected and actual outputs before the repair. The full-name row matches and is the only row connected to a one-test-passed slip. The empty-last-name row expects Ada but gets Ada with an extra trailing space, enlarged under a magnifier, and is marked No.](01.37-check-correctness.png)

The small green slip is true: the existing full-name test passes. But its arrow reaches only the first row. The second row reveals the problem the request concerns. The magnifier highlights a space between `Ada` and the closing quotation mark. Quotation marks show the boundaries of the text; they are not part of the displayed name.

A **test** compares an actual result with an expected one for specified inputs. Python's `assertEqual` performs that equality check. A passing test supports the case it checks; it does not supply evidence for an input it never tried. [Python's test cases and equality checks](https://docs.python.org/3.12/library/unittest.html#basic-example)

Choose checks for both sides of this request:

| Case | Inputs: first name, last name | Expected output | Why check it? |
| --- | --- | --- | --- |
| Empty last name | `"Ada"`, `""` | `"Ada"` | The requested repair. `""` means empty text. |
| Full name | `"Ada"`, `"Lovelace"` | `"Ada Lovelace"` | Behavior that must keep working. |

Keep these expectations independent of the implementation being checked. If the program returns `"Ada "`, copying that into the expected answer would make a test pass while preserving the problem. Read tests the agent adds as well as the code: the input and expected result must still match the request.

After a repair, save the files and run both checks yourself in the same project folder. Read the named results and the test count, not only the final `OK`. Python's verbose test runner lists individual tests; tests can also be skipped, so check that the relevant cases actually ran. Zero tests, a skipped case or a command error leaves a gap. [Test runner](https://docs.python.org/3.12/library/unittest.html#command-line-interface) · [Skipped tests](https://docs.python.org/3.12/library/unittest.html#skipping-tests-and-expected-failures)

Running the command yourself confirms what the saved candidate does. Choosing the expected answers yourself checks a different thing: whether success still means what the request asked for. Both matter. An agent's completion message or an earlier run on different files cannot replace this comparison.

<details>
<summary>Try it: a passing check can miss the problem</summary>

This optional rehearsal checks the original program; it does not ask an agent to repair it. Leave your earlier `name-practice` folder available for the final assignment.

You need permission to create a disposable local folder and Python 3 installed. These commands use only its standard library and were checked with Python 3.12. Use a terminal of your choice, or the terminal introduced in [Meet GitHub Copilot](../04-meet-github-copilot/README.md). No Copilot account or additional package is needed here.

Create a new folder called `check-practice`. Save `names.py` in it:

```python
def display_name(first_name, last_name):
    return first_name + " " + last_name
```

Beside it, save `test_names.py`:

```python
import unittest
from names import display_name


class DisplayNameTests(unittest.TestCase):
    def test_full_name(self):
        self.assertEqual(display_name("Ada", "Lovelace"), "Ada Lovelace")

    def test_empty_last_name(self):
        self.assertEqual(display_name("Ada", ""), "Ada")
```

Check that your terminal's current folder is `check-practice`, then use your system's commands:

| Action | Windows | macOS/Linux |
| --- | --- | --- |
| Confirm Python | `py -3 --version` | `python3 --version` |
| Run only the full-name test | `py -3 -m unittest -v test_names.DisplayNameTests.test_full_name` | `python3 -m unittest -v test_names.DisplayNameTests.test_full_name` |
| Run both tests | `py -3 -m unittest -v` | `python3 -m unittest -v` |

The first test command should report one test and `OK`. It explicitly selects only `test_full_name`, even though both tests exist. The second should report two tests: `test_full_name` passes; `test_empty_last_name` fails, ending with `FAILED (failures=1)`. Its comparison shows `'Ada ' != 'Ada'`: the actual result has an extra space. This expected failure demonstrates why the green summary alone was insufficient.

If Python is unavailable, an import fails, the named tests do not run or the result differs, stop and compare the folder and saved files with the supplied versions. Finish when you can connect each test to a row in the picture and explain the mismatch. Leave the failure visible; the final assignment owns the repair. To reset, replace these two files with the supplied versions. When finished, close and remove only `check-practice`.

</details>

After the repair, both expected outputs must match. That is evidence for these two cases, not a guarantee for every possible name. Whitespace-only inputs, missing first names and other formats would need agreed behavior and further checks if the task required them.

If a check fails, keep the original request and the actual mismatch together. Next, [use that evidence to give focused feedback](../07-how-do-we-give-feedback-without-losing-the-goal/README.md).

**Choose expected answers first. Check the requested case and what must stay.**

[Topic overview](../README.md) · [Supporting research](research.md)
