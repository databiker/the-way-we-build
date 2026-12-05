# Writing The Way We Build

Use the [chapter index](../README.md#read-the-book) to locate the learner in the story. The chapter file is the single authoritative source: develop its lesson briefs into manuscript prose in place. Do not keep a parallel story map, lesson inventory or competing manuscript. Sessions adapt the same examples and outcomes for live teaching.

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

Before drafting, answer four short questions. What can the learner already do? What new idea do they need now? What example or observable result will make it concrete? Which idea can wait? For a worked brief, see [lesson 01.03](../chapters/01-the-agent.md#0103--giving-the-model-time-to-think).

| Field | Example for lesson 01.03 |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What they learn now | On supported models, reasoning effort changes how much computation the model can spend. |
| Example they can picture | Keep the model and sticking-door problem fixed, change effort, then compare the answer and elapsed time. |
| What waits | Context comes next. Tools and the agent loop follow. |

**Editorial check:** Could a first-time learner try this example using only ideas the story has already introduced?

## Develop lessons in place

Use `### NN.NN · Lesson title` for a stable lesson heading. Treat an assigned ID as durable: when inserting a new lesson, choose an unused ID (normally using the current chapter number as its prefix) and place it in teaching order rather than renumbering existing lessons. When splitting or moving a chapter, retain the original IDs of the moved lessons and update affected links. IDs are stable references, not a guarantee of the current chapter number. The lessons moved from Chapter 12 into Chapters 13–17 retain their original 12.xx IDs. Outline-stage lessons may contain Teaching point, Definition, Story example, Practical check and Takeaway. Replace or integrate those fields as the lesson becomes prose; retain the learning intent and any important evidence or exercise. The chapter opening records the learner's starting point; the ending bridges to the next question.

For a live-session adaptation, link to the source chapter and lesson IDs. Slide numbers may differ from book order; reconcile by stable IDs and titles, not by slide number. Keep format-specific delivery notes in the session, not as a second explanation of the concept.

Let each format spend its time differently. A reader can linger over *Managing the desk* and return to it later. In a live session, use that time for learners to compare their two runs and discuss an unexpected result. Preserve the teaching point and the evidence of learning across both formats.
