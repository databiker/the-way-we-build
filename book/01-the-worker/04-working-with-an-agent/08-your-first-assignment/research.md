# Research · Your first assignment

[Guide 01.10](README.md)

Verified 2026-12-08. Operational guidance applies to the current documented desktop VS Code Chat view and Copilot harness; no installed VS Code version, authenticated Copilot turn or Windows/macOS UI trial was exercised. Python fixture/reference verification used Linux, Python 3.12.16.

## Evidence and scope

- **Prerequisite continuity.** Read accepted 01.09, 01.37 and 01.38 at context revision [`b608749e2136a47fe6ddda8186e53c42dadd908f`](https://github.com/databiker/the-way-we-build/tree/b608749e2136a47fe6ddda8186e53c42dadd908f/book/01-the-worker/04-working-with-an-agent). [01.09's research](https://github.com/databiker/the-way-we-build/blob/b608749e2136a47fe6ddda8186e53c42dadd908f/book/01-the-worker/04-working-with-an-agent/04-meet-github-copilot/research.md) owns the initial two-file name-practice fixture, environment orientation and official control capture. The accepted 01.38 guide supplies focused feedback and unchanged expected answers. These accepted snapshots contain that teaching; the production base's pending manuscripts are not cited as equivalent evidence. No sibling guide or renderer code is copied into this PR.
- **Current setup and session controls.** Microsoft, [Quickstart: Complete your first task with an agent](https://code.visualstudio.com/docs/agents/quickstart), dated 2026-12-02, “Prerequisites” and Chat view in “2. Build the app”: approved access, folder trust, File > Open Folder, new chat and Copilot / Agent / Auto / Manual permissions. “If your screen looks different” documents access/policy and allowance limits. The exercise adapts these controls to the supplied Python folder; it is not Microsoft's web-app exercise. This is documentation support, not installed-build verification.
- **Manual permissions and inspection.** Microsoft, [Manage approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals), dated 2026-12-02, “Copilot approvals,” “Tool approval,” “Permission levels”: inspect tool inputs/path; Allow Once or Skip; runtime decisions, saved approvals and rules can allow calls automatically. Microsoft, [Use tools with agents](https://code.visualstudio.com/docs/agents/run/tools.md), “Review tool calls and results”: inspect expanded inputs/output. The assignment's two-file boundary is an authored instruction, not a sandbox guarantee.
- **Independent verification and stopping.** Microsoft quickstart above, “4. Verify the result yourself” and “Stop, revise, or undo the work”: agent validation does not replace the learner's review; follow up with observed mismatches; stopping does not undo completed actions. Our known-answer script is an authored check independent of the repair, not a documented Copilot feature or empirical claim about agent reliability.
- **Python setup and commands.** Microsoft, [Getting Started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial), “Understand the Python setup” and “Install a Python interpreter”: Python interpreter is separately installed; Windows uses `py -3 --version`, Linux/macOS `python3 --version`. The guide's terminal-only path does not use extension services or external packages. Python Software Foundation, [unittest, Python 3.12.16](https://docs.python.org/3.12/library/unittest.html), “Basic example,” “Command-Line Interface” and “Test Discovery”: `assertEqual`, `test` methods, verbose output, standard-library runner and `test*.py` discovery. Python [repr](https://docs.python.org/3.12/library/functions.html#repr) supports printable representation; the exact displayed quoted names were checked locally. Windows and macOS launcher commands are documentation-supported, not executed here.

## Executed local reference path

On 2026-12-08 extracted all five Python fenced blocks from the exact README into a fresh temporary folder. Ran the following in independent subprocesses with Python 3.12.16, suppressing bytecode caching with `-B` during verification:

| State | Action | Observed result |
| --- | --- | --- |
| Starting files | `python3 -m unittest -v` | One `test_full_name`, `OK`, exit 0. |
| Starting function plus supplied independent check | `python3 check_names.py` | Both full names match; Ada/Grace empty-last-name results contain an extra space; 2 mismatches, exit 1. |
| Reference repair plus retained and added test | `python3 -m unittest -v` | `test_full_name` and `test_empty_last_name`, both pass, exit 0. |
| Reference repair plus supplied independent check | `python3 check_names.py` | All four literal expected answers match; `PASS: all 4 known answers match`, exit 0. |
| Deliberately hardcoded Ada-only empty-name repair | Same independent check | Grace empty-name mismatch detected; 1 mismatch, exit 1. |
| Reset from supplied starting blocks, check file removed | `python3 -m unittest -v` | Original one-test baseline passes again, exit 0. |

These observations validate the authored fixture, reference repair, negative control and reset. They do not report an actual Copilot investigation, generated edit, desktop trial, model comparison or first-time-reader completion. The known answers are literal names specified before implementation; the checker imports the function but does not derive expectations from its output. Passing them does not establish universal name validation. Whitespace normalization, absent first names and non-string inputs are outside scope.

## Illustration and exercise boundaries

The whole-page artwork is a constructed conceptual sequence. Empty ledger boxes are pending checks; no checkmarks or terminal output purport to show an executed agent session. Actual generation inputs and original-byte provenance are in `source/brief.md`; exact generation prompt is separate. Main prose supplies a readable reference repair and the optional panel supplies environment, permissions, commands, expected outputs, independent known answers, failure handling, stop/reset and cleanup. The transition introduces The Work's data setting only after completing this AI-beginner local assignment.
