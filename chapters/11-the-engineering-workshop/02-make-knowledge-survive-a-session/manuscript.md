# Make knowledge survive a session

**Status:** Draft manuscript

The worker leaves a drawing on the desk. Tomorrow's worker needs its version, authority and unfinished decisions.

### 11.03 · Durable knowledge and templates

Record a decision where it belongs: “Missing current observation remains unknown; contract version and source record linked.” The repository preserves approved meaning; the work item preserves this assignment's current evidence and blockers. Do not copy an entire chat into a rule file or make a private note outrank the product contract.

Close the conversation. Ask a fresh session to reconstruct the verified state from the repository and work item. Can it identify what ran locally and what remains untested in Fabric? If not, improve the existing handoff. A template helps when it makes the next reader ask those necessary questions; it is not a reason to maintain a second status inventory.

### 11.04 · A contract between two processes

Two investigators leave different prose summaries. The next worker must compare their sources. A small structured form makes that easier:

```json
{
  "version": 1,
  "asset": "training:source/customer-history",
  "candidate": "recorded-commit-or-capture",
  "state": "unknown",
  "evidence": [],
  "reason": "source definition unavailable"
}
```

This is a proposed local contract, not a Fabric API response. Require version 1, a nonempty asset/candidate and state verified or unknown. Verified requires evidence references; unknown requires a reason. JSON can represent a structured value; checking its fields does not prove its claims. [Python: JSON module](https://docs.python.org/3/library/json.html)

Create two records in the training work's output folder: one verified using a real local comparison, one unknown using the form above. Use Python's json loader to parse both, then add checks for these rules. Deliberately remove the unknown reason and verify rejection. Also inspect the referenced evidence: a nonempty invented URL must not pass factual review.

The handoff preserves uncertainty instead of hiding it in an empty source list. Chapter 13 expands this small idea into a model discovery contract.

[Chapter overview](../README.md) · [Next section](../03-design-the-harness/manuscript.md)

