# Harness engineering and validation

Shape reliable agent behavior with bounded execution, checks, review and repair; use evidence to improve the workshop proportionately.

## Guides

1. [What is harness engineering?](01-what-is-harness-engineering.md)
2. [What is a guardrail?](02-what-is-a-guardrail.md)
3. [Validation and evidence](03-validation-and-evidence.md)
4. [What should be checked deterministically?](04-what-should-be-checked-deterministically.md)
5. [What is an independent test oracle?](05-what-is-an-independent-test-oracle.md)
6. [What is independent review?](06-what-is-independent-review.md)
7. [Check the repair, then improve the workshop](07-check-the-repair-then-improve-the-workshop.md)
8. [How do nested loops work?](08-how-do-nested-loops-work.md)
9. [When should a harness stop or escalate?](09-when-should-a-harness-stop-or-escalate.md)
10. [What is a trace?](10-what-is-a-trace.md)
11. [What is an evaluation?](11-what-is-an-evaluation.md)
12. [How do we build an evaluation dataset?](12-how-do-we-build-an-evaluation-dataset.md)
13. [How do we detect regressions in the workshop?](13-how-do-we-detect-regressions-in-the-workshop.md)
14. [How can untrusted context mislead an agent?](14-how-can-untrusted-context-mislead-an-agent.md)
15. [What are minimum effective instructions?](15-what-are-minimum-effective-instructions.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **11.05, 11.06:** Explain harness engineering: guardrails, deterministic checks, validation, human approval, bounded execution, review and repair loops, nested loops and stopping conditions. Examine traces, evaluations, repeatability and minimum effective instructions. Run a bounded implement–check–review–repair loop, preserve human release gates, stop on a blocker and compare one targeted workshop change with the same acceptance criteria. Introduce nested loops through the worker checking a repair, a second worker reviewing it and the team improving the procedure. Apply the same equipped environment to coordinated factory work in the Factory.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
