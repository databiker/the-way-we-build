# Run discovery at scale

**Status:** Draft manuscript

Two investigations can share a procedure without sharing one worker's desk.

### 12.06 · Discover broadly, deliver incrementally

Use the two Chapter 12 models as a bounded batch. A human coordinator assigns one investigator per model with read-only scope and the same output contract. Start with at most two simultaneous investigations. Record each model/capture, caller, attempt and result separately; reduce concurrency if the source throttles or access fails. Parallel discovery does not authorize simultaneous implementation.

For the local simulation, campaign.py emits successful records for both models and a separate denied attempt for churn. It checks the records sequentially; it does not benchmark concurrent service extraction. Compare the failed attempt's source identity with the successful retry and preserve both captures. Never represent it as a third invented model.

In the live exercise, temporarily withhold one investigator's upstream-definition access through the organizer's test setup, without changing shared grants yourself. That attempt stops with the observed unknown. Retry only the blocked investigation after the approved issue is resolved; leave the other model's valid evidence intact unless its source version changed.

Aggregate only validated findings and retain a separate failed/unknown disposition. Count models investigated and attempts separately: two models, potentially three attempts. The appearance of a common source is a reconciliation clue, not proof that all transformations or security are identical.

Stop after one selective retry or 30 minutes per model and hand off remaining uncertainty. A ready, independently verified migration need not wait for every estate investigation. The next process decides what the shared evidence means for actual platform work.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

