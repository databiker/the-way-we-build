# Find opportunities in the codebase

**Status:** Draft manuscript

The platform works, but similar normalization code now appears in one notebook and its module. Should there be one shared operation?

### 12.16 · The optimization factory

Inspect implemented assets and their contracts before proposing a consolidation. Optimization here concerns the codebase and architecture. Chapter 17 separately asks whether our workshop procedures need improvement.

Chapter 6 already asked you to extract clean_region in the module and both notebook starter cells. Inspect your current work first. If complete, record reuse/no change and link that earlier work. Do not propose the same extraction again. Its original starter contained three inline uppercase rules: one module expression and two cells in one notebook; the completed design has one shared rule and three caller locations.

For a repeatable hands-on experiment, copy this section's [practice folder](practice/) into a new disposable folder. It supplies an **isolated pre-extraction rehearsal**, not deployed notebook exports: normalization.py has january_region, february_region and received_region with three repeated rules. display_label deliberately trims whitespace while preserving case. Its independent check supplies concrete expected values.

With Python 3.11+, run python3 -B check_local.py from the copied folder. Expect PASS. Keep an untouched sibling copy as baseline, record its file hashes or commit and edit only the working copy. Delete those two copies to reset; do not revert the completed shared Chapter 6 implementation.

The campaign's optimization.json is a constructed proposal for this isolated exercise. Migration model IDs there are illustrative context, not evidence that the scratch module is deployed. A real Chapter 6 utility change affects its actual ingestion callers; any downstream churn/growth effect requires the connected path and a consumer check.

The possible benefit in this tiny case is one place to maintain the rule. We have no measured speed gain to claim. Performance, unused-asset and drift proposals require their own telemetry and consumer evidence.

[Chapter overview](../README.md) · [Next section](../02-combine-rules-and-judgment/manuscript.md)

