# Create and verify a shortcut

**Status:** Draft manuscript

The worker has an assignment, an address and an approved badge. Now inspect what changes.

### 03.05 · Work order 01: Create a shortcut

Use the Chapter 2 source and a disposable lakehouse in a capacity-backed training workspace. The organizer must establish creator access, intended-reader access and a restricted user with destination visibility but no source access on the tested path. Record actual workspace/item IDs, callers and interface date. If this setup is unavailable, follow the constructed trace below and leave live execution pending.

The organizer must select and verify **passthrough** for the shortcut connection and a caller-passthrough read route before testing source denial. A delegated SQL endpoint can use the item owner at the target; the restricted caller lacking source access may then still read. If the endpoint is delegated, perform the source-denial comparison through an approved caller-passthrough OneLake/Spark route, or leave that check pending and stop the live assignment. Record the actual authentication modes; do not infer them from a same-tenant target.

Confirm CustomersWO01 is absent in the destination. Under Tables, choose the new-shortcut action, select Microsoft OneLake, navigate to the recorded source workspace, lakehouse and Delta table, and give the reference the agreed name. Compare the full address before confirming. Follow the current [same-tenant guide](https://learn.microsoft.com/en-us/fabric/onelake/create-onelake-shortcut) if the interface differs. Do not substitute a similarly named table.

Inspect Manage shortcut and compare its target with the work order. In the destination SQL analytics endpoint, as the intended reader, run:

```sql
SELECT CustomerId, CustomerName, Region
FROM dbo.CustomersWO01
ORDER BY CustomerId;
```

Expect C101/Alder Bikes/West, C102/Harbor Tools/West and C103/Summit Coffee/East. Compare all values. If endpoint visibility lags, have the organizer inspect synchronization instead of creating a second table.

Use a separate signed-in browser profile for the restricted user and repeat the same verified caller-passthrough read path. Confirm the caller and effective grants. Expect source authorization failure without customer values. A misspelled table, unavailable endpoint or failed sign-in does not demonstrate that boundary. Security varies by access path. [Microsoft: shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security)

Here is a **constructed trace**, not a tenant observation:

| Evidence | Example result | Judgment |
| --- | --- | --- |
| Full target details | Recorded workspace/item/table match | Target check passes. |
| Intended read | Three exact records above | This read passes. |
| Restricted read | Confirmed passthrough caller, source authorization failure | Expected denial on this path. |
| Agent summary only | “Created successfully” | Insufficient. |

Allow two repairs of an identified selection/naming mistake or 30 minutes. Missing permission or an unsupported path stops the run; do not broaden grants. Preserve target/caller/query/error/time evidence even when blocked.

To reset, stop dependent readers and delete only CustomersWO01 in the disposable destination. Verify its absence and the source's unchanged records. Deletion removes the reference, not its source. Preserve Chapter 2's shortcut. Chapter 5 repeats from this reset, rather than from an already finished job.

Another engineer can now inspect the result. Next we will give those records a shared history.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

