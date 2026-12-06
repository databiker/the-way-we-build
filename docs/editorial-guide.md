# Writing The Way We Build

Use the [book index](../README.md#read-the-book) to locate a part, topic and individual guide. Topic indexes establish scope and reading order; each guide is its own canonical Markdown file. Book pages and live sessions present the same guides.

## Guiding intent

Demystify modern data and analytics engineering in an agentic world through an approachable, connected story: **the worker, the work, the workshop, and the factory**. The [opening story](../README.md) is the narrative spine of the collection.

- **The worker** discovers how to operate: models, reasoning, context, memory, tools and the agent loop. Picture an agent as a worker, the context window as a desk and available project knowledge as a filing cabinet.
- **The work** is worth understanding in its own right: follow a business need through data storage, processing, architecture, semantics, models and consumption. The worker is a recurring thread, not a required character in every picture.
- **The workshop** equips the shared engineering environment with repositories, work orders, identities, instructions, tools, skills, organizational memory, harnesses and safeguards.
- **The factory** grows out of work we understand, coordinating repeatable discovery, planning, execution and optimization with evidence, feedback and human accountability. The workshop is the environment; the factory is the repeatable process operating through it.

The individual illustrated guide is the fundamental unit of value. Each answers a recognizable question and uses the illustration to make a concept intuitive, not as decoration for the prose. Topics collect related guides; their sequence builds increasingly sophisticated understanding. An overview guide may introduce related ideas briefly; give consequential mechanisms their own subsequent guides rather than expanding the overview into a miniature textbook. Treat planned outline slots as coverage commitments to research and develop, not as completed explanations. Readers can follow the whole story or consult one guide with the prerequisites they already know.

Build the mental model before introducing technical vocabulary. Ground the explanation in authoritative evidence and make the analogy's limits clear. Approachability does not mean shallowness: give consequential concepts their own guides rather than compressing entire disciplines into a few guides. Use a character, comparison, diagram, narrative, exercise or work order only when it helps explain the concept. The continuing customer example connects the story and the practical path without forcing every guide to become an assignment.

This intent governs the collection's scope, concept progression, writing, illustration and review. Judge a guide by what it makes understandable and how it contributes to the story; retain practical exercises and verification where they serve that purpose.

## Reader and destination

The primary reader is an analyst or analytics engineer who understands tables, reports and a business question, but may be new to VS Code, Git, programming, Fabric engineering and coding agents. Leaders and other readers can follow the illustrated concepts without performing every exercise; the optional practical path uses supplied examples to apply and verify the ideas. Introduce code by reading and changing a small working example before asking the reader to create a larger one.

Across the collection, the reader should understand the following capabilities. The practical path demonstrates them through concrete work:

- Give a coding agent a bounded outcome, help it discover authoritative project context, inspect its actions and independently check its result. Explain the worker, desk, filing cabinet and workshop pictures and where each stops matching the technology.
- Build a small customer-churn path from approved source access through reusable ingestion, conformed data, a contracted Gold product and a semantic model. Justify layer boundaries, grain, identity and calculation choices; prove correctness with known records, filters, reruns and denied-access cases.
- Configure and evaluate a Fabric data agent and deliver a small Fabric App over the governed analytical interface. Compare both with independent expected answers and verify the deployed user's access and experience. Understand the application stack: frontend, Rayfin services, app-owned data and APIs, Fabric connectors, server-side logic and storage, identity and authorization, and deployment/operation. Where a workflow needs to persist decisions or take action, keep its application state separate from governed analytical definitions. The first app remains a bounded read-only vertical slice; later examples add only justified capabilities.
- Equip a shared workshop so a fresh agent can complete an outcome-only work order from discoverable guidance, tools and examples. Use bounded review-and-repair loops, evidence and human decision gates, then test whether a targeted workshop change helps.
- Run a small migration through discovery, reconciliation, approved planning and verified delivery. Reuse a shared asset across two models, keep unknowns and blocked work visible, and produce a codebase optimization proposal that enters the same planning process.
- Distinguish a plausible plan, a passing local check, deployed behavior and operational readiness. Recover from a failed run, compare release parity, identify an accountable owner and retain enough evidence for the next person to continue.

The journey grows from understanding one worker, to understanding the work, to equipping a workshop another worker can use, then coordinating repeatable delivery in a factory. Those are increases in understanding and responsibility, not a change from approachable storytelling to a glossary. Revisit the same objects and business question as their relationships grow. A procedure book teaches a skill; the worker's ability to call a tool remains separate. A factory coordinates work through an environment; it is not another name for the repository or a promise of autonomy.

### Continuing example and practical assumptions

Use one small synthetic customer history with an agreed churn definition, source identities, expected customer-month records and independently calculated answers. Introduce the business question in the Work; settle row meaning and time boundaries before Gold and express the calculation in the semantic model. Include duplicates, missing keys, a late or corrected record, an empty period and restricted data. Keep reference answers independent of the code or agent being checked.

The Work's examples assume organizer-supplied approved access and a prepared source or local fixtures. Do not require a learner to create identities, shortcuts, work orders or shared repositories before those concepts are introduced. Optional practice may use an existing work order as a simple desired result. The Workshop revisits the shortcut with a resettable target, an approved identity and a formal work order, then repeats it from the same baseline using skills and tools. Supply resets so comparisons start with equivalent state.

The Factory returns to the question as a migration: supply a deployed training legacy model and a second model sharing its customer source, with upstream definitions, known answers and a resettable target. The Work gives the learner assets to recognize and reuse. Do not pretend a model built on the new platform is evidence about a legacy deployment. Use an inaccessible dependency to practice recording unknowns.

**Delivery assumptions:** Some local fixtures and rehearsal scripts exist, but the full synthetic history, legacy baseline, expected answers, reset procedure, training identities and sandbox backlog are not established as a tested end-to-end exercise. Develop them with the first owning guide and reuse them thereafter. Each practical guide must state the needed permissions, environment, supported versions, expected result, reset/cleanup and stop condition. A worked trace is not a demonstrated hands-on outcome.

Fabric capacity, tenant enablement, source-specific identity support, approved MCP tooling, data-agent and Fabric Apps availability must be checked before declaring exercises runnable. Verify the actual source and identity path. Use the same canonical guide for book pages and live demonstrations.

## Carry a question across the parts

Give the reader something they can now understand and a reason to read on. The Worker ends with a small local agent assignment. The Work starts with a business question and follows the data to an analytical experience. The Workshop returns to how another worker can reliably perform the work, and the Factory shows how many such jobs are coordinated. Revisit an idea when it has a new purpose; do not force every concept into the continuing exercise.

## Make the actors visible

The learner chooses a goal and judges the result. The illustrated engineer makes the software easier to picture. When the character acts, say what happened in the actual environment. The model proposes running a test, the agent runtime invokes the available tool, and the learner can inspect its output.

Use an analogy for one relationship at a time. A larger desk illustrates how much context fits. The model’s training stays the same when the desk gets bigger. A doorway illustrates a shortcut’s reference to data elsewhere. Permission to read the target still needs its own explanation.

## Research before writing

The worker, desk, file cabinet, workshop and factory form a connected mental model that helps the reader carry ideas across topics. They are teaching devices, not a theory of how a model or runtime behaves. Establish the real mechanism and evidence first; change the analogy when it conflicts with that evidence.

Match evidence to the claim: a product specification establishes supported behavior, a study establishes results under its conditions, and an engineering case study illustrates a practice. Neither analogy nor confident prose proves effectiveness. Use the [research procedure](../.github/skills/research-guide/SKILL.md) when evidence is missing or uncertain.

Keep citations close to the claims they support. Record unresolved questions and useful evidence in an optional linked note in the topic's `research/` folder. Maintain evidence independently of the guide, without creating a second content hierarchy. Distinguish published evidence, local observations, proposed exercises and our own engineering recommendations. Do not report a proposed experiment as observed. Exclude evidence notes from the published book and companion slides. Reuse sufficient existing research; do not make source collection a ceremony.

## Brief each guide once

Before drafting, answer four short questions. What does the reader already understand? What new idea do they need now? What illustration, example or observable result will make it concrete? Which idea can wait? For a worked brief, see [guide 01.03](../book/01-the-worker/01-models-and-reasoning/01.03-giving-the-model-time-to-think.md).

| Field | Example for guide 01.03 |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What they learn now | On supported models, reasoning effort changes how much computation the model can spend. |
| Picture and supporting words | Show the same model spending different amounts of effort on a difficult question; distinguish more deliberation from better information. No controlled experiment is required to explain this concept. |
| What waits | Context comes next. Tools and the agent loop follow. |

**Editorial check:** Could a first-time reader understand this guide using only ideas the story has already introduced, and try the example if it includes one?

## Develop guides in place

Use one file per concept with `# NN.NN · Guide title` and its stable ID in the filename. When inserting a new guide, choose an unused ID; place it in teaching order through the topic index rather than renumbering existing guides. IDs need not match a part or topic number. Move a guide rather than duplicate it, and update affected links.

Compose the explanation and artwork together. Preserve useful evidence and exercises without requiring an exercise for every guide. A guide should answer one central question; split consequential ideas when the explanation otherwise becomes too broad. Use the brief questions internally, not as repeated lesson-plan fields.

For a live-session adaptation, link directly to the canonical guide file and stable ID. Slide numbers may differ from book order; reconcile by ID and title. Keep delivery notes in the session rather than creating a second explanation.

## Topic and guide contracts

Use the [topic template](templates/topic.md) and [guide template](templates/guide.md). The [root README](../README.md#work-on-the-book) defines file ownership. Topic indexes contain a concise scope and an ordered list of guide links; they do not repeat the guide content. Keep artwork, research and shared practice close to their owning topic and link to them from the guides that use them.

Calibrate against the actual reference artwork linked from the [visual guide](visual-guide.md). Existing prose and vector prototypes are drafts, not automatic style standards. Begin with the reader's question; introduce terminology when it helps; make the answer visible; carry the insight into the next concept. Templates define structure, not rigid paragraph counts.

## Guide completion

The status records demonstrated progress, not aspiration. Use one of these stages:

| Status | Evidence |
| --- | --- |
| `Draft outline` | Planned concept and scope. |
| `Draft manuscript` | Developed supporting copy; artwork may be missing, provisional or unverified. This existing label is retained for compatibility. |
| `Illustrated draft` | Actual artwork is committed and linked inline, the author has inspected the integrated result against the visual standard, and technical claims have supporting evidence. Independent acceptance is still pending. |
| `Reviewed` | The illustrated draft has passed independent fresh-context review of the actual candidate artwork and explanation; material visual, technical and editorial findings have been resolved and re-reviewed. Record that candidate and disposition in the PR/work-order handoff. |

Do not infer a higher status from an image's presence, a composition brief, a passing structural check, or an earlier review of different content. Existing drafts retain their status until evaluated. A standalone outline or copy review is not acceptance of a completed illustrated guide.

Material revisions invalidate affected acceptance: return to the appropriate draft status and review again. Mark `Reviewed` only after the completion criteria are met; report any blocked review or rendering honestly. A reviewed guide does not imply that optional live exercises or a deployment have been executed, or that the book is publication-ready. Human merge approval remains separate.
