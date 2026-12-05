# Start with a work order

**Status:** Draft manuscript

The doorway has an address. Before the worker opens another one, put the assignment on the desk.

### 03.01 · Meet the work order

“Make the customer data available” hides several decisions. Which data? Available to whom? What counts as proof? A **work order** records the result so worker and reviewer can judge the same thing.

Here is Work Order 01:

> Expose the approved source customer table as CustomersWO01 in the disposable destination lakehouse. Preserve the source. Verify the exact target, the three customer records and the agreed allowed and denied read cases. Record callers, results and time. Stop if the approved access path is unavailable.

Before execution, the organizer records the actual tenant, source workspace/item IDs and table path, destination IDs and approved test identities. Use Chapter 2's same-tenant OneLake table with C101, C102 and C103. CustomersWO01 must be absent; Chapter 2's existing Customers reference remains untouched. Names alone cannot distinguish two identically named tables.

The promised result is one verified reference. The boundary is the supplied source and disposable target. The worker can select permitted tools without changing acceptance. A paper trace later lets you judge acceptance; it cannot demonstrate live access.

### 03.02 · Who has the keys?

A badge names the worker; a lock decides which room they can enter. **Identity** names a user or workload. **Authentication** establishes who is calling. **Authorization** decides which actions that identity may perform.

Draw two lines: creator to destination, then reader through shortcut to source. Label caller, resource and expected outcome on each. Creation requires the documented destination write and target read permissions; a destination grant alone does not prove target access. [Microsoft: shortcut permissions](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security)

Suppose the creator succeeds but a second reader cannot read the source. Those observations can both be correct. Record creation separately from reading, and never put credentials in the evidence. Next we will choose which badge belongs on each line.

[Chapter overview](../README.md) · [Next section](../02-choose-the-right-identity/manuscript.md)

