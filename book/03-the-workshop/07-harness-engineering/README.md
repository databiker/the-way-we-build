# Harness engineering and validation

Shape reliable agent behavior with bounded execution, checks, review and repair; use evidence to improve the workshop proportionately.

## Guides

- [11.05 · What is harness engineering?](11.05-what-is-harness-engineering.md)
- [11.18 · What is a guardrail?](11.18-what-is-a-guardrail.md)
- [12.01 · Validation and evidence](12.01-validation-and-evidence.md)
- [11.19 · What should be checked deterministically?](11.19-what-should-be-checked-deterministically.md)
- [11.20 · What is an independent test oracle?](11.20-what-is-an-independent-test-oracle.md)
- [11.21 · What is independent review?](11.21-what-is-independent-review.md)
- [11.06 · Check the repair, then improve the workshop](11.06-check-the-repair-then-improve-the-workshop.md)
- [11.22 · How do nested loops work?](11.22-how-do-nested-loops-work.md)
- [11.23 · When should a harness stop or escalate?](11.23-when-should-a-harness-stop-or-escalate.md)
- [11.07 · What is a trace?](11.07-what-is-a-trace.md)
- [11.08 · What is an evaluation?](11.08-what-is-an-evaluation.md)
- [11.24 · How do we build an evaluation dataset?](11.24-how-do-we-build-an-evaluation-dataset.md)
- [11.25 · How do we detect regressions in the workshop?](11.25-how-do-we-detect-regressions-in-the-workshop.md)
- [11.26 · How can untrusted context mislead an agent?](11.26-how-can-untrusted-context-mislead-an-agent.md)
- [11.09 · What are minimum effective instructions?](11.09-what-are-minimum-effective-instructions.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **11.05, 11.06:** Explain harness engineering: guardrails, deterministic checks, validation, human approval, bounded execution, review and repair loops, nested loops and stopping conditions. Examine traces, evaluations, repeatability and minimum effective instructions. Run a bounded implement–check–review–repair loop, preserve human release gates, stop on a blocker and compare one targeted workshop change with the same acceptance criteria. Introduce nested loops through the worker checking a repair, a second worker reviewing it and the team improving the procedure. Apply the same equipped environment to coordinated factory work in the Factory.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
