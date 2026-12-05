# Design the harness

**Status:** Draft outline

Introduce harness engineering as a way to shape reliable agent behavior.

### 11.05 · What is harness engineering?

A capable engineer receives the right tools, an organized desk, rules for safe work and feedback from the environment. Harness engineering shapes how a model can reason, act and operate reliably. The harness encompasses runtime, tools, context assembly, constraints, execution loops and feedback. Repository guidance and skills can help shape behavior within it.

Run the same task with one targeted change to instructions, tools or validation. Compare outcomes rather than assuming more structure is better.

Aim for minimum effective augmentation.

### 11.06 · Check the repair, then improve the workshop

Return to the worker checking a repair in Chapter 5. Now a second worker inspects the whole result against the original work order; a passing individual check may still leave an incomplete assignment. Show an inner implement-and-check cycle, an outer independent review-and-repair cycle and a separate improvement cycle that asks whether the workshop caused avoidable difficulty. Use a trace with a local test that passes while a requirement remains unmet so the difference is visible.

Equip the training workshop with a bounded procedure: keep the acceptance criteria fixed, inspect evidence before repair, return material revisions for fresh review, and stop for missing access, unsafe scope expansion or an exhausted attempt/time budget. Preserve human merge and release decisions. Carry findings and unresolved work in the durable handoff rather than depending on the worker remembering a long conversation.

Have a fresh agent attempt the same bounded change from a recorded baseline, then compare one targeted guidance or validation improvement against that baseline. Distinguish changes the author can make in repository guidance from capabilities controlled by the runtime. A loop describes how work is revisited; it does not make a model infallible. Chapter 17 will evaluate this improvement practice using accumulated campaign evidence.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
