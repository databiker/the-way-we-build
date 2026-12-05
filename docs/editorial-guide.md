# Writing The Way We Build

Use the [chapter index](../README.md#read-the-book) to locate the learner in the story. The chapter overview and briefs establish editorial intent; linked `manuscript.md` files are the authoritative teaching content. Develop narrative outlines into manuscript prose in place, within the scope set by the brief. Sessions adapt the same examples and outcomes for live teaching.

## Guiding intent

Demystify agentic work and Microsoft Fabric through an approachable, connected story that builds from simple concepts into increasingly advanced understanding and engineering practice. The friendly storybook style and familiar mental models are the teaching method. Picture an agent as a worker, its context window as a desk, a repository as a filing cabinet, an environment as a workshop and an Azure DevOps task as a work order. Each relationship gives the reader a foundation for the next idea.

Build the reader's mental model before introducing the technical vocabulary it supports. Introduce terms when they become useful, connect the picture to the real mechanism and make the analogy's limits clear. Keep that approachability as the depth increases, so the reader can reason about and apply sophisticated ideas with an accurate understanding of the technology.

This intent governs the book plan, chapter briefs, writing and review. Planning translates it into specific learner outcomes; the loops evaluate and improve the work against it.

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

## Research before writing

The worker, desk, file cabinet, workshop and factory form a connected mental model that helps the reader carry ideas across chapters. They are teaching devices, not a theory of how a model or runtime behaves. Establish the real mechanism and evidence first; change the analogy when it conflicts with that evidence.

Use the [research-section skill](../.github/skills/research-section/SKILL.md) to discover original papers, technical reports, official documentation, specifications, original engineering posts and talks that support the intended explanation. Match the source to the claim: a product specification can establish supported behavior, a study can establish a result under its conditions, and an engineering case study can illustrate a practice. Neither analogy nor a confident explanation proves effectiveness.

Keep citations close to the claims they support. Record unresolved questions and useful evidence in the section's optional sibling `research.md`. Maintain evidence independently of the manuscript, without creating a second content hierarchy. Distinguish published evidence, local observations, proposed exercises and our own engineering recommendations. Do not report a proposed experiment as observed. Exclude `research.md` from the published book and companion slides. Reuse sufficient existing research; do not make source collection a ceremony.

## Brief each lesson once

Before drafting, answer four short questions. What can the learner already do? What new idea do they need now? What example or observable result will make it concrete? Which idea can wait? For a worked brief, see [lesson 01.03](../chapters/01-the-agent/01-meet-the-model/manuscript.md#0103--giving-the-model-time-to-think).

| Field | Example for lesson 01.03 |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What they learn now | On supported models, reasoning effort changes how much computation the model can spend. |
| Example they can picture | Keep the model and sticking-door problem fixed, change effort, then compare the answer and elapsed time. |
| What waits | Context comes next. Tools and the agent loop follow. |

**Editorial check:** Could a first-time learner try this example using only ideas the story has already introduced?

## Develop lessons in place

Use `### NN.NN · Lesson title` for a stable lesson heading. Treat an assigned ID as durable: when inserting a new lesson, choose an unused ID (normally using the current chapter number as its prefix) and place it in teaching order rather than renumbering existing lessons. When splitting or moving a chapter, retain the original IDs of the moved lessons and update affected links. IDs are stable references, not a guarantee of the current chapter number. The lessons moved from Chapter 12 into Chapters 13–17 retain their original 12.xx IDs. Use these questions internally; the reader should see a scene-led narrative, not five repeated labeled fields. In an outline, describe the scene, the concept it introduces, the observable check and the insight to carry forward. Develop that plan into prose in the same section file. Keep the existing learning intent, evidence and exercises.

For a live-session adaptation, link to the source section and lesson IDs. Slide numbers may differ from book order; reconcile by stable IDs and titles, not by slide number. Keep format-specific delivery notes in the session, not as a second explanation of the concept.

Let each format spend its time differently. A reader can linger over *Managing the desk* and return to it later. In a live session, use that time for learners to compare their two runs and discuss an unexpected result. Preserve the teaching point and the evidence of learning across both formats.

## Chapter and section contracts

Use the [chapter overview template](templates/chapter-overview.md) and [section template](templates/section.md). The [root README](../README.md#work-on-the-book) defines file ownership and the shared authoring route. Use the chapter template consistently: each chapter README contains the overview, learner question, observable chapter outcome, ordered section briefs and transition. Each brief links directly to its manuscript and describes purpose, observable outcome, and scope and handoff. Keep the brief concise and specific to the learning progression; do not reproduce global instructions or lesson prose. The manuscript may carry a reader-facing orientation, but the chapter brief owns the intended scope.

Follow the scene-led style in [Chapter 1, section 2](../chapters/01-the-agent/02-from-the-file-drawer-to-the-desk/manuscript.md). [Chapter 5, section 2](../chapters/05-tools-mcp-and-skills/02-teach-the-agent-a-procedure/manuscript.md) applies the same voice to a later concept. Begin with the learner's need; introduce terminology only when it helps; give the reader something to inspect; carry the result into the next scene. The templates define structure, not a rigid paragraph count or mandatory phrases.

Use `Draft outline` for a narrative plan and `Draft manuscript` for developed reader-facing prose. Chapter overview status reflects the chapter as a whole; sections may mature at different rates. Do not mark a section complete merely because it conforms to the template.
