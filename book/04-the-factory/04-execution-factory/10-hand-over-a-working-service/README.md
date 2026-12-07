# Hand over a working service

**Guide ID:** 15.01

**Status:** Draft outline

The inspection record travels with the delivered machine so its next operator can recognize a stopped or failing run. Supply a deliberately failed training deployment or validation and the last known good state. Stop dependent work, inspect the release and runtime evidence, then restore or roll forward using the exercise's supported recovery procedure. Recheck identity, data contract and model parity before changing readiness.

Complete the small legacy churn migration from the earlier factory guides, including its agreed analytical consumer check. Verify that the shared change still serves the second model; do not rebuild shared data separately to make each model pass. Compare independent reference answers and access behavior before and after release.

Hand the result to another reader with the deployed version, configuration and run evidence, expected freshness, failure signals, owner and recovery steps. Ask them to diagnose one stale-data or failed-run case and identify the decision needed. Keep this a training release with operational evidence, not a claim that the example establishes production-scale reliability.

[Topic overview](../README.md) · [Supporting research](research.md)
