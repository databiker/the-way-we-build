# Close the loop

**Status:** Draft outline

Verify production behavior and update the work records that inform later planning.

### 12.15 · Close the loop with production evidence

A merged shortcut definition is not enough to unblock a transformation if the shortcut is not yet deployed and readable through the intended identity. Completed code and deployed behavior are different kinds of evidence. After implementation and review, verify the deployed asset, identity, data contract and model parity as applicable. Link the work item to code and validation evidence; update the asset inventory and backlog state. Subsequent planning reconciles this updated state.

Trace a training change from commit to deployment and runtime verification. Update its work record only to the state supported by evidence, then re-evaluate downstream readiness.

Every completed change becomes trustworthy context for the next one.

### 15.01 · Hand over a working service

The inspection record travels with the delivered machine so its next operator can recognize a stopped or failing run. Supply a deliberately failed training deployment or validation and the last known good state. Stop dependent work, inspect the release and runtime evidence, then restore or roll forward using the exercise's supported recovery procedure. Recheck identity, data contract and model parity before changing readiness.

Complete the small legacy churn migration from Chapters 12–14, including its agreed analytical consumer check. Verify that the shared change still serves the second model; do not rebuild shared data separately to make each model pass. Compare independent reference answers and access behavior before and after release.

Hand the result to another reader with the deployed version, configuration and run evidence, expected freshness, failure signals, owner and recovery steps. Ask them to diagnose one stale-data or failed-run case and identify the decision needed. Keep this a training release with operational evidence, not a claim that the example establishes production-scale reliability.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
