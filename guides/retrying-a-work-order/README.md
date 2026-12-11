# How do retries repeat a job without repeating its effects?

![WO-324 through a crash and a retry. Blind creation leaves issues 1 and 2. Keyed creation leaves issue 1 alone. Both ledgers record one completion.](retrying-a-work-order.png)

A worker can successfully create an issue and then stop before the queue records completion. On a retry, the queue knows which work order to dispatch. Its missing completion record cannot tell the worker whether the issue already exists.

## What happened in the test

We started each run with an empty local issue tracker. The first worker committed issue #1 for WO-324, then exited before updating the completion ledger. A fresh worker received the same work order.

| Retry policy | Issues after interruption | Issues after retry | Final completions |
|---|---|---|---:|
| Create on every attempt | #1 | #1 and #2 | 1 |
| Enforce one issue per work-order key | #1 | #1 | 1 |

Run `python3 source/retry_test.py` from this guide directory to reproduce both histories. The fixture uses SQLite and separate worker processes. Its issue numbers are local. A unique constraint on the destination’s work-order key makes repeated creation idempotent. The same logical request keeps the same key across attempts. GitHub’s issue-creation endpoint is not the keyed destination in this demonstration. If your design searches for an existing issue by a marker before creating one, concurrent workers can both see a miss. Account for that race before relying on the lookup.

## Where this applies

In the experimental GitHub Agentic Workflows v1.4.8 work queue, a work item gets one attempt by default. When retries are enabled, a worker may repeat an effect applied before completion was recorded. The replay command answers a different question: given a captured activation snapshot, what dispatch would the queue predict? It starts no worker. See the [v1.4.8 work queue release notes](https://github.github.com/gh-aw/blog/2026-12-05-release-notes-v1-4-8/#migrate-an-existing-ledger-and-check-retry-behavior).

For the service design behind stable request identifiers and atomic handling of retries, see the [Amazon Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).
