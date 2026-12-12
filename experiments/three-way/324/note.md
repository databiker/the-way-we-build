# Two tries, one issue

A retry can repeat the whole job. To avoid a second issue, the worker needs a way to recognize the result of its first attempt. This property is called **idempotence**.

[View the illustrated guide](note.png)

## What happened to issue #42?

In this invented example, a worker has one job to do, reporting a broken bell. It assigns the intended report a stable code, B7, before its first attempt. It includes B7 in the original issue body when it creates #42. The worker then stops before the queue records completion. If another attempt is available, the next worker can use B7 to find #42, skip creation and finish successfully. A genuinely new report needs its own code, even if the text is identical.

## Where the example depends on the worker

The stamp is an illustrative worker convention. GitHub’s create-issue endpoint documents a body field and offers no documented atomic uniqueness check for that code. The issue here is the worker’s output, separate from any task issue that represents queued work.

This approach assumes a single writer for that code, no outstanding earlier create request, a durable and verifiable marker, and a reliable view of existing issues, including closed ones. Two workers could both see no match and create duplicates. A missed search result, changed marker, ambiguous match or uncertain earlier request calls for verification before proceeding. Where available, an API that atomically ties the operation to a unique request ID can handle competing retries.

## Sources

- [GitHub Agentic Workflows v1.4.8 release notes, December 5, 2026](https://github.github.com/gh-aw/blog/2026-12-05-release-notes-v1-4-8/#migrate-an-existing-ledger-and-check-retry-behavior) describe the gap between applying effects and recording completion. One attempt is the default.
- [GitHub Work Queue reference, protocol v5](https://github.github.com/gh-aw/reference/work-queue/) explains the attempt limit, release of an interrupted dispatch and the finish commit.
- [GitHub REST API, Create an issue](https://docs.github.com/en/rest/issues/issues#create-an-issue) lists the fields available when opening an issue.
- [Malcolm Featonby, Making retries safe with idempotent APIs, AWS Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains caller-provided identifiers, reconciliation and atomic recording of results.
