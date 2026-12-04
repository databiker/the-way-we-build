# Writing The Way We Build

Use [STORY.md](../STORY.md) for the reader’s journey. The chapter manuscript is the canonical telling of that part of the story. [lessons.tsv](../lessons.tsv) inventories the original 62 lesson ideas and examples. When drafting a chapter, turn those entries into an explanation a newcomer can follow. A separate slide deck can draw on the same example and outcome.

## Carry a question across the chapter break

Give the reader something they can now do and a reason to read on. The opening three chapters show the pattern.

| Chapter | Where the learner starts | What they can do by the end |
| --- | --- | --- |
| 1 · The agent | They may be opening VS Code for the first time. | Given a small function, compare two agent runs that add a test. Check the result and explain what changed when they varied one setting. |
| 2 · The Fabric world | They have seen an agent work locally. A business leader now has a question about customer churn. | Trace where the customer table lives and explain what a lakehouse shortcut points to. This raises a practical question. Who can create the shortcut and read the data? |
| 3 · The first work order and identity | They can already explain the shortcut and its target. | Complete Work Order 01 in the training lakehouse. Check the target, query it as the intended identity and record the result. |

The same idea can appear twice for good reason. Chapter 2 introduces a shortcut so the learner can recognize one. Chapter 3 gives them a purpose and the identity concepts they need to create one. Keep Week 1’s local test exercise distinct from that first formal work order.

## Make the actors visible

The learner chooses a goal and judges the result. The illustrated engineer makes the software easier to picture. When the character acts, say what happened in the actual environment. The model proposes running a test, the agent runtime invokes the available tool, and the learner can inspect its output.

Use an analogy for one relationship at a time. A larger desk illustrates how much context fits. The model’s training stays the same when the desk gets bigger. A doorway illustrates a shortcut’s reference to data elsewhere. Permission to read the target still needs its own explanation.

For a technical claim that can change, cite the relevant product documentation near the claim. For an exercise, describe what was actually observed in a training environment. A plausible answer from an agent still needs checking.

## Brief each lesson once

Before drafting, answer four short questions. What can the learner already do? What new idea do they need now? What example or observable result will make it concrete? Which idea can wait? The [reasoning-effort example](../STORY.md#a-four-field-lesson-brief) shows a completed brief.

Let each format spend its time differently. A reader can linger over *Managing the desk* and return to it later. In a live session, use that time for learners to compare their two runs and discuss an unexpected result. Preserve the teaching point and the evidence of learning across both formats.
