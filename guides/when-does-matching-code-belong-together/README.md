# When does matching code belong together?

![A scanner flags a 30-day limit. A worker checks the refund and exchange policies and finds that each team can change its own deadline.](when-does-matching-code-belong-together.png)

A duplicate-code check can search recent changes the same way every time. Comparing the structure of the code can surface a match even when someone renamed a variable. Deciding whether two pieces should share an implementation takes another kind of evidence. Read the rule each piece implements and check who relies on it.

## A three-pair trial

We compared the literal text of three pairs of Python function bodies, then parsed each body with Python’s `ast` module and compared the trees after replacing variable names with a common name. These tiny examples isolate what each check can see. The recommendations come from reading the stated requirements.

| Pair | Literal text | Normalized structure | Recommendation |
| --- | --- | --- | --- |
| Two label fields both use `return label.strip()` under one naming rule | Match | Match | Consider one shared cleanup. |
| Two ticket forms use `return title.strip()` and `return heading.strip()` under one title rule | Miss | Match | Propose the same cleanup for both forms. |
| Refunds and exchanges both use `return days <= 30` under independently owned policies | Match | Match | Keep the decisions separate. A refund deadline change should leave the exchange deadline alone. |

A structural match earns a closer look. The agent can gather the calling code, policy and ownership evidence, then explain a recommendation for a person to review. Ask what should happen to the second use if the first rule changes tomorrow.

## Sources

GitHub Next’s factory tour describes its Duplicate Code Detector using Serena to inspect recent changes and file a bounded number of findings. The Python trial above is a small illustration of candidate selection. It uses a different implementation.

- [GitHub Agentic Workflows · Meet the Workflows: Continuous Simplicity](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows-continuous-simplicity/)
- [GitHub Next · Duplicate Code Detector workflow](https://github.com/githubnext/agentics/blob/main/workflows/duplicate-code-detector.md)
- [Python · Abstract syntax trees](https://docs.python.org/3/library/ast.html)
