# The execution factory

Pick up ready work, apply proportionate review and orchestration, and close the loop with production evidence and ownership.

## Guides

1. [The execution factory](01-the-execution-factory.md)
2. [How does a worker claim ready work?](02-how-does-a-worker-claim-ready-work.md)
3. [Why isolate a worker’s execution context?](03-why-isolate-a-worker-s-execution-context.md)
4. [Pull requests and quality gates](04-pull-requests-and-quality-gates.md)
5. [How do we match review and validation to risk?](05-how-do-we-match-review-and-validation-to-risk.md)
6. [Automation and orchestration](06-automation-and-orchestration.md)
7. [What happens when an execution attempt fails?](07-what-happens-when-an-execution-attempt-fails.md)
8. [What is the difference between merged and delivered?](08-what-is-the-difference-between-merged-and-delivered.md)
9. [Close the loop with production evidence](09-close-the-loop-with-production-evidence.md)
10. [Hand over a working service](10-hand-over-a-working-service.md)

## Scope notes

Existing scope and practical outcomes to preserve as these guides develop (IDs remain stable across topics).

- **12.12:** Execute an approved work order using the shared workshop and current prerequisite status. Claim an approved ready item, recheck current prerequisites and use a fresh agent in an isolated branch to implement only that outcome. Keep implementation scoped to ready work; delivery review and coordination follow.
- **12.13, 12.14:** Apply proportionate review, quality gates and repeatable orchestration. Run change review and appropriate checks; test conflicting claims, blocked work and a failed validation without allowing them to bypass the release gate. Do not treat orchestration or a merged change as proof of deployed behavior.
- **12.15, 15.01:** Verify production behavior and update the work records that inform later planning. Verify runtime identity, product contract and model parity after deployment; exercise recovery, record operational ownership and reevaluate downstream work only on current evidence. Close the migration with release evidence, freshness and failure signals, an owner and a recovery note. Test the operational handoff; systematic codebase improvement follows in the optimization factory.

[Part overview](../README.md) · [Book index](../../../README.md#read-the-book)
