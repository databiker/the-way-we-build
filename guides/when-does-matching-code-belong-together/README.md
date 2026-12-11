# Why does Peli use both a scanner and an agent?

![A golden ticket credits Peli’s Agent Factory. Serena’s tools locate two pieces of parser code. The agent skips routine matches and files an issue about duplicated error handling.](./when-does-matching-code-belong-together.png)

In GitHub Next’s Duplicate Code Detector, the agent uses Serena’s code tools to inspect recently changed files, find function definitions and compare related code elsewhere in the repository. The magnifying glass stands for those lookups. They give the agent concrete code and locations it can revisit, even when two functions use different names.

A location alone does not tell a maintainer what deserves a fix. The agent examines how the code is used, skips routine repetition and describes the maintenance risk of a significant match. The workflow can file up to three issues, each with locations, impact and a suggested change. A later review decides whether to change the code.

The parser names and line numbers on the page are illustrative. Repeated imports can be ordinary. Two copies of the same error-handling rule can deserve an issue because a future fix could reach just one copy.

## Sources

- [Don Syme, Peli de Halleux and Mara Kiefer · Meet the Workflows: Continuous Simplicity](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows-continuous-simplicity/)
- [GitHub Next · Duplicate Code Detector workflow and reporting criteria](https://github.com/githubnext/agentics/blob/main/workflows/duplicate-code-detector.md)

## Supporting trial

We compared the literal text of three pairs of Python function bodies, then parsed each body with Python’s `ast` module and compared the trees after replacing variable names with a common name. These tiny examples isolate what each check can see. The recommendations come from reading the stated requirements.

| Pair | Literal text | Normalized structure | Recommendation |
| --- | --- | --- | --- |
| Two label fields both use `return label.strip()` under one naming rule | Match | Match | Consider one shared cleanup. |
| Two ticket forms use `return title.strip()` and `return heading.strip()` under one title rule | Miss | Match | Propose the same cleanup for both forms. |
| Refunds and exchanges both use `return days <= 30` under independently owned policies | Match | Match | Keep the decisions separate. A refund deadline change should leave the exchange deadline alone. |

This local trial illustrates one kind of structural comparison. The factory uses Serena’s code tools. [Python abstract syntax trees](https://docs.python.org/3/library/ast.html)
