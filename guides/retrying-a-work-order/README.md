# Why did trying again make two tickets?

![The worker opens ticket #1 and stops before checking Done. Trying again can create ticket #2 or reuse #1.](retrying-a-work-order.png)

Imagine asking an assistant to open one ticket. It opens ticket #1, then stops before checking **Done**. When it restarts, that empty box tells it something about its checklist. The ticket box could already contain the ticket.

In our local test, we gave the worker the same work order twice. One ticket system opened a new ticket for every request. The other kept one ticket per work-order number. **WO-324** was the number on both attempts. Engineers call a stable identifier used this way an *idempotency key*.

Before enabling retries, try the owl’s test. Stop the worker after ticket #1 opens and before it checks Done. Start it again with the same work-order number. Check the ticket system: does that number still lead to ticket #1 alone?

## What happened in the test

We started each run with an empty local issue tracker. The first worker committed issue #1 for WO-324, then exited before updating the completion ledger. A fresh worker received the same work order.

| Retry policy | Issues after interruption | Issues after retry | Final completions |
|---|---|---|---:|
| Create on every attempt | #1 | #1 and #2 | 1 |
| Enforce one issue per work-order key | #1 | #1 | 1 |

Run `python3 source/retry_test.py` from this guide directory to reproduce both histories. The fixture uses SQLite and separate worker processes. Its issue numbers are local. A unique constraint on the destination’s work-order key makes repeated creation idempotent. The same logical request keeps the same key across attempts. GitHub’s issue-creation endpoint is not the keyed destination in this demonstration. If your design searches for an existing issue by a marker before creating one, concurrent workers can both see a miss. Account for that race before relying on the lookup.

## Where this applies

In the experimental GitHub Agentic Workflows v1.4.8 work queue, a work item gets one attempt by default. When retries are enabled, a worker may repeat an effect applied before completion was recorded. Replay shows which job the queue would send from a saved snapshot. Retry sends the worker to do the job again. See the [v1.4.8 work queue release notes](https://github.github.com/gh-aw/blog/2026-12-05-release-notes-v1-4-8/#migrate-an-existing-ledger-and-check-retry-behavior).

For the service design behind stable request identifiers and atomic handling of retries, see the [Amazon Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).
