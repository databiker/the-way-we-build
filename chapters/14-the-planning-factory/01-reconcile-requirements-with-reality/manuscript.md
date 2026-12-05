# Reconcile requirements with reality

**Status:** Draft manuscript

The investigator found customer history. The planner still does not know whether anything needs building.

### 12.07 · The planning factory

Lay four records side by side: discovered requirement, deployed platform state, repository definition and existing work. Each answers a different question. A file in Git is not proof of deployment; a similarly named table is not proof of an equivalent contract.

For each of the two model discoveries, compare the source identity, row meaning, correction rules, security and freshness with Chapter 7's candidate shared data. The legacy fixture is already corrected. Trace which new-platform inputs recreate those corrected records and retain the independent known-answer comparison. If only a source name matches, equivalence remains unresolved.

The shared prerequisite is **dbo.ch07_gold**, the contracted Gold product, plus Customer and Month dimensions where required. Silver remains upstream conformance. Map legacy Cust/Period/Region/State/Seats/Eligible/Lost to customer_id/month/region/status/seats/eligible/lost and compare exact records/meaning. Both models may reuse this Gold product; growth does not need its loss flags. Silver verification alone cannot establish Gold parity.

Use these local training cases:

| Requirement | Current evidence | Proposed disposition |
| --- | --- | --- |
| Customer history for both models | Contracted Gold dbo.ch07_gold candidate; existing WO-PRODUCT-VERIFY | Link verification work once; reuse only after proof. |
| Churn analytical measures | Chapter 8 candidate and known answers | Verify/extend the bounded model connection. |
| Growth Active Seats | Legacy definition, no verified target measure | Propose model-specific connection/measure work. |
| Denied discovery attempt | Upstream definition unknown | Investigate; do not approve guessed implementation. |

In the live path inspect deployed IDs/versions and the sandbox backlog, not only the JSON's illustrative platform entry. Record each reuse, link, extend, refactor or create decision with its evidence and owner. A no-change decision is useful output when evidence supports it.

Planning is the smallest justified delta. It should not automatically open Bronze, Silver and Gold tasks for every model. Next we will settle reuse and access before drawing execution arrows.

[Chapter overview](../README.md) · [Next section](../02-reuse-work-and-resolve-access/manuscript.md)

