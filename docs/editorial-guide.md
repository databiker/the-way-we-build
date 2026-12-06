# Writing The Way We Build

Use the [chapter index](../README.md#read-the-book) to locate the learner in the story. The chapter overview and briefs establish editorial intent; linked `manuscript.md` files are the authoritative teaching content. Develop outlines into illustrated concept guides in place, within the scope set by the brief. Sessions adapt the same examples and outcomes for live teaching.

## Guiding intent

Demystify agentic work and Microsoft Fabric through an approachable, connected story that builds from simple concepts into increasingly advanced understanding and engineering practice. The primary deliverable is a connected series of illustrated concept guides. The friendly storybook visual language and familiar mental models are the teaching method, not decoration for an existing essay. Picture an agent as a worker, its context window as a desk, a repository as a filing cabinet, an environment as a workshop and an Azure DevOps task as a work order. Each relationship gives the reader a foundation for the next idea.

Build the reader's mental model before introducing the technical vocabulary it supports. Compose the picture, labels, supporting words and takeaway together around the idea the reader needs next. A comparison, diagram or small scene can teach directly; do not force a fictional story or exercise into every guide. Connect the picture to the real mechanism and explain limitations where they matter to understanding, without repeating qualifications that add no insight. Keep that approachability as the depth increases, so the reader can reason about and apply sophisticated ideas with an accurate understanding of the technology.

This intent governs the book plan, chapter briefs, writing and review. Planning translates it into specific learner outcomes; the loops evaluate and improve the work against it.

## Reader and destination

The primary reader is an analyst or analytics engineer who understands tables, reports and a business question, but may be new to VS Code, Git, programming, Fabric engineering and coding agents. Leaders can follow the same story and inspect its evidence; the practical path assumes the reader will try the work with supplied examples. Introduce code by reading and changing a small working example before asking the reader to create a larger one.

By the end, the reader should be able to:

- Give a coding agent a bounded outcome, help it discover authoritative project context, inspect its actions and independently check its result. Explain the worker, desk, filing cabinet and workshop pictures and where each stops matching the technology.
- Build a small customer-churn path from approved source access through reusable ingestion, conformed data, a contracted Gold product and a semantic model. Justify layer boundaries, grain, identity and calculation choices; prove correctness with known records, filters, reruns and denied-access cases.
- Configure and evaluate a Fabric data agent and deliver a small Fabric App over the governed analytical interface. Compare both with independent expected answers and verify the deployed user's access and experience.
- Equip a shared workshop so a fresh agent can complete an outcome-only work order from discoverable guidance, tools and examples. Use bounded review-and-repair loops, evidence and human decision gates, then test whether a targeted workshop change helps.
- Run a small migration through discovery, reconciliation, approved planning and verified delivery. Reuse a shared asset across two models, keep unknowns and blocked work visible, and produce a codebase optimization proposal that enters the same planning process.
- Distinguish a plausible plan, a passing local check, deployed behavior and operational readiness. Recover from a failed run, compare release parity, identify an accountable owner and retain enough evidence for the next person to continue.

The journey grows from one local assignment (Chapters 1–5), to a working analytical product (6–10), to a workshop another worker can use (11), then repeatable coordinated delivery (12–17). Those are increases in responsibility, not a change from approachable storytelling to a glossary. Revisit the same objects and business question as their relationships grow. A procedure book teaches a skill; the worker's ability to call a tool remains separate. A factory coordinates work through an environment; it is not another name for the repository or a promise of autonomy.

### Continuing example and practical assumptions

Use one small synthetic customer history with an agreed churn definition, source identities, expected customer-month records and independently calculated answers. Introduce the business question in Chapter 2; settle the row meaning and time boundaries before implementing the Gold product in Chapter 7, then express the analytical calculation in Chapter 8. Include duplicates, missing keys, a late or corrected record, an empty period and restricted data. Keep the reference answers independent of the code or agent being checked. Supply reset points so comparisons begin with equivalent state; repeating the shortcut assignment must not accidentally test an already completed change.

Chapters 12–15 return to that question as a migration: supply a deployed training legacy model and a second small model sharing its customer source, with upstream definitions, known answers and a resettable target. The working assets from Chapters 6–10 give the learner something concrete to recognize and reuse. Do not pretend a model built on the new platform is evidence about a legacy deployment. Use a denied or inaccessible dependency to practice recording unknowns without inventing requirements.

**Unverified delivery assumptions:** The synthetic fixtures, starter code, legacy baseline, expected answers, reset procedure, training identities and sandbox backlog are planned teaching assets, not supplied or tested by this book-plan review. Develop each with its first owning exercise and reuse it thereafter. Chapter 1 supplies its local starter and reset; Chapter 2 introduces the customer fixture and read-only Fabric access; Chapter 3 supplies the shortcut target, permission boundary and reset; Chapter 4 supplies the training repository and backlog; Chapters 6–8 add runnable transformations and reference answers; Chapter 12 supplies the legacy migration baseline. Each practical chapter must state the permissions, environment, supported tool versions, expected result, reset/cleanup and stop condition it needs. A reader without access may inspect a clearly labeled worked trace; that does not demonstrate the hands-on outcome.

Fabric capacity, tenant enablement, source-specific identity support, approved MCP tooling, data-agent and Fabric Apps availability must be checked for the teaching environment before its exercises are declared runnable. Verify the actual source and identity path rather than promise a universal setup. Package a book page for independent practice and adapt the same lesson into a live demonstration or discussion; companion sessions do not create a second set of definitions.

## Carry a question across the chapter break

Give the reader something they can now do and a reason to read on. The opening three chapters show the pattern.

| Chapter | Where the learner starts | What they can do by the end |
| --- | --- | --- |
| 1 · The agent | They may be opening VS Code for the first time. | Given a small function, compare two agent runs that add a test. Check the result and explain what changed when they varied one setting. |
| 2 · The Fabric world | They have seen an agent work locally. A business leader now has a question about customer churn. | Trace where the customer table lives and explain what a lakehouse shortcut points to. This raises a practical question. Who can create the shortcut and read the data? |
| 3 · The first work order and identity | They can already explain the shortcut and its target. | Complete Work Order 01 in the training lakehouse. Check the target, query it as the intended identity and record the result. |

The same idea can appear twice for good reason. Chapter 2 introduces a shortcut so the learner can recognize one. Chapter 3 gives them a purpose and the identity concepts they need to create one. Keep Week 1’s local test exercise distinct from that first formal work order.

## Make the actors visible

The learner chooses a goal and judges the result. The illustrated engineer makes the software easier to picture. When it matters to the learner's understanding, connect the character's action to what happens in the actual environment. The model proposes running a test, the agent runtime invokes the available tool, and the learner can inspect its output.

Use an analogy for one relationship at a time. A larger desk illustrates how much context fits. The model’s training stays the same when the desk gets bigger. A doorway illustrates a shortcut’s reference to data elsewhere. Permission to read the target still needs its own explanation.

## Research before writing

The worker, desk, file cabinet, workshop and factory form a connected mental model that helps the reader carry ideas across chapters. They are teaching devices, not a theory of how a model or runtime behaves. Establish the real mechanism and evidence first; change the analogy when it conflicts with that evidence.

Use the [research-section skill](../.github/skills/research-section/SKILL.md) to discover original papers, technical reports, official documentation, specifications, original engineering posts and talks that support the intended explanation. Match the source to the claim: a product specification can establish supported behavior, a study can establish a result under its conditions, and an engineering case study can illustrate a practice. Neither analogy nor a confident explanation proves effectiveness.

Keep citations close to the claims they support, using unobtrusive source links; keep research detail and nonessential qualifications in the authoring notes. Record unresolved questions and useful evidence in the section's optional sibling `research.md`. Maintain evidence independently of the manuscript, without creating a second content hierarchy. Distinguish published evidence, local observations, proposed exercises and our own engineering recommendations. Do not report a proposed experiment as observed. Exclude `research.md` from the published book and companion slides. Reuse sufficient existing research; do not make source collection a ceremony.

## Brief each lesson once

Before drafting, answer four short questions. What can the learner already do? What new idea do they need now? What should the illustration make clear, and what supporting words or practice does the learner need? Which idea can wait? For a worked brief, see [lesson 01.03](../chapters/01-the-agent/01-meet-the-model/manuscript.md#0103--giving-the-model-time-to-think).

| Field | Example for lesson 01.03 |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What they learn now | On supported models, reasoning effort changes how much computation the model can spend. |
| Picture and supporting words | Show the same model with less or more deliberation on a difficult question. Explain the time/compute trade-off; no controlled experiment is needed for this concept. |
| What waits | Context comes next. Tools and the agent loop follow. |

**Editorial check:** Can a first-time reader understand the idea from the combined picture and words using only concepts already introduced? Where practice is needed, can they attempt and check it?

## Develop lessons in place

Use `### NN.NN · Lesson title` for a stable lesson heading. Treat an assigned ID as durable: when inserting a new lesson, choose an unused ID (normally using the current chapter number as its prefix) and place it in teaching order rather than renumbering existing lessons. When splitting or moving a chapter, retain the original IDs of the moved lessons and update affected links. IDs are stable references, not a guarantee of the current chapter number. The lessons moved from Chapter 12 into Chapters 13–17 retain their original 12.xx IDs. Use these questions internally; the reader should see an illustrated explanation, not repeated lesson-planning fields. In an outline, describe the idea, visual relationship and insight to carry forward; include practical work when it serves the outcome. Develop that plan into the guide in the same section file. Preserve the learning intent and evidence; retain exercises where needed and place detailed setup in practice material rather than every concept guide.

For a live-session adaptation, link to the source section and lesson IDs. Slide numbers may differ from book order; reconcile by stable IDs and titles, not by slide number. Keep format-specific delivery notes in the session, not as a second explanation of the concept.

Let each format spend its time differently. A reader can linger over *Managing the desk* and return to it later. In a live session, use that time for learners to compare their two runs and discuss an unexpected result. Preserve the teaching point and the evidence of learning across both formats.

## Chapter and section contracts

Use the [chapter overview template](templates/chapter-overview.md) and [section template](templates/section.md). The [root README](../README.md#work-on-the-book) defines file ownership and the shared authoring route. Use the chapter template consistently: each chapter README contains the overview, learner question, observable chapter outcome, ordered section briefs and transition. Each brief links directly to its manuscript and describes purpose, observable outcome, and scope and handoff. Keep the brief concise and specific to the learning progression; do not reproduce global instructions or lesson prose. The manuscript may carry a reader-facing orientation, but the chapter brief owns the intended scope.

Use the actual visual references linked from the [visual guide](visual-guide.md) or chapter overview to calibrate the guide before writing. Existing drafts are content to improve, not automatic style standards. Begin with the learner's need; show the relationship, introduce terminology when useful, and carry the insight into the next guide. The templates define structure, not a rigid paragraph count or mandatory phrases.

Use `Draft outline` for a narrative plan and `Draft manuscript` for developed guide content. Chapter overview status reflects the chapter as a whole; sections may mature at different rates. Do not mark a section complete merely because it conforms to the template.
