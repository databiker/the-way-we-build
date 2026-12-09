# Research · How do we know the result is correct?

[Guide 01.37](README.md)

Verification date: 2026-12-08. Scope: Python 3.12 standard-library checks and the supplied local name-display example. No live Copilot session is reported.

## Evidence

- **Test meaning and comparison.** Python Software Foundation, [unittest, Python 3.12.16](https://docs.python.org/3.12/library/unittest.html#basic-example), “Basic example” and “Organizing test code”: tests exercise particular inputs, `assertEqual` compares actual and expected values, and named methods form test cases. Opened the relevant source sections. Limit: the framework does not decide whether an expected answer expresses the user's request.
- **Selecting checks and reading results.** Same documentation, [Command-Line Interface](https://docs.python.org/3.12/library/unittest.html#command-line-interface), “Test Discovery” and [Skipping tests and expected failures](https://docs.python.org/3.12/library/unittest.html#skipping-tests-and-expected-failures): individual methods can be selected; `-v` lists tests; no arguments invokes discovery; skipped checks are reported and can coexist with `OK`. Applicable to the supplied standard-library example. A successful selected check does not establish that another case ran.
- **Independent expectations.** Our engineering recommendation: derive the expected outputs from the original request, retain the preserved full-name case, read new tests, and rerun on the saved candidate. This is an authored practice, not a measured claim that rerunning removes every possible error. Independence of the expected answer differs from independently executing a command.
- **Continuity actually inspected.** Accepted integration snapshot [0309982cea97a16f9cf7e17dd5e8af8114ea30dc](https://github.com/databiker/the-way-we-build/tree/0309982cea97a16f9cf7e17dd5e8af8114ea30dc/book/01-the-worker/04-working-with-an-agent): [01.09](https://github.com/databiker/the-way-we-build/blob/0309982cea97a16f9cf7e17dd5e8af8114ea30dc/book/01-the-worker/04-working-with-an-agent/04-meet-github-copilot/README.md) supplies the original two-file fixture, a full-name-only test and read-only Copilot investigation. [01.36](https://github.com/databiker/the-way-we-build/blob/0309982cea97a16f9cf7e17dd5e8af8114ea30dc/book/01-the-worker/04-working-with-an-agent/05-how-do-we-inspect-what-the-agent-changed/README.md) inspects a constructed empty-last-name conditional repair, without running it. These are accepted unmerged prerequisite contents; the main-based outlines at production base are not cited as containing this material. This PR changes only 01.37. It leaves focused feedback to 01.38 and the Copilot repair assignment to 01.10.

## Practice evidence and limits

The picture is a constructed comparison of the original function, not a product screenshot or a recorded agent turn. Its expected values are authored from the request. The optional exercise creates a separate `check-practice` folder; it does not alter the earlier `name-practice` baseline or perform the first agent assignment.

Independently executed on 2026-12-08 with Python 3.12.16: extracted both Python blocks from this guide into a clean temporary folder. `python3 -m unittest -v test_names.DisplayNameTests.test_full_name` ran exactly one passing test, exit 0. `python3 -m unittest -v` ran exactly two tests: full name passed, empty last name failed with `'Ada ' != 'Ada'`, exit 1. Direct calls returned exactly `'Ada Lovelace'` and `'Ada '`. The supplied files were unchanged by these runs. Temporary files were removed.

A separate local check replaced only the temporary `names.py` with the illustrative conditional repair inspected in 01.36; the same two tests then passed. This confirms the small example's described before/after relationship. That repair is not part of this guide's learner rehearsal and was not made by Copilot. Windows launcher commands are inherited from the documented setup in 01.09; they were not executed here. Installed editor UI, live Copilot work and first-time-reader completion were not exercised.

There is no empirical claim about general agent reliability, no production deployment, and no guarantee for names outside the two agreed cases.
