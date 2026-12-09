# Writing The Way We Build

Use the [book index](../README.md#read-the-book) to locate a part, topic and individual guide. Topic indexes establish scope and reading order; each guide is its own canonical Markdown file. Book pages and live sessions present the same guides.

## Guiding intent

Demystify modern data and analytics engineering in an agentic world. The four connected parts follow the capabilities of the worker, the craft of the work, the engineering environment (the workshop), and repeatable delivery (the factory).

**Teach the real concept first.** Ground the explanation in authoritative evidence, name the technology in plain language, and make its actual behavior visible through a concrete example or illustration. Use a metaphor only when it improves understanding; it must never substitute for the mechanism or dictate the content. Teaching characters and scenic metaphors are optional. The recurring owl and shared page surroundings follow the visual standard. The four-part story connects the concepts, not a fictional setting that every guide must inhabit.

Each illustrated guide answers one recognizable question and delivers a satisfying insight. Several related concepts can belong in that explanation; a technical term does not automatically need its own guide. Give a consequential mechanism its own guide when it needs room to become clear. Topics build increasingly sophisticated understanding. A reader can follow the collection in order or consult a guide using its stated or established prerequisites. Approachability does not mean shallowness. Choose examples that clarify the concept and retain practical verification where it helps.

## Reader and destination

The primary reader is an analyst or analytics engineer who understands tables, reports and a business question, but may be new to VS Code, Git, programming, Fabric engineering and coding agents. Leaders and other readers can follow the illustrated concepts without performing every exercise; the optional practical path uses supplied examples to apply and verify the ideas. Introduce code by reading and changing a small working example before asking the reader to create a larger one.

The Worker stands on its own for readers new to AI. When a task helps, choose something familiar such as reading a file or finding an instruction. Introduce AI terms as needed, and keep data engineering, analytics and Fabric prerequisites in The Work and later parts.

Across the collection, the reader should understand the following capabilities. The practical path demonstrates them through concrete work:

- Give a coding agent a bounded outcome, help it discover authoritative project context, inspect its actions and independently check its result. Explain the actual model, runtime, context assembly, tools and engineering environment, including the limits of any comparison used.
- Build a small analytical path from approved source access through reusable ingestion, conformed data, a contracted Gold product and a semantic model. Justify layer boundaries, grain, identity and calculation choices; prove correctness with known records, filters, reruns and denied-access cases.
- Configure and evaluate a Fabric data agent and deliver a small Fabric App over the governed analytical interface. Compare both with independent expected answers and verify the deployed user's access and experience. Understand the application stack: frontend, Rayfin services, app-owned data and APIs, Fabric connectors, server-side logic and storage, identity and authorization, and deployment/operation. Where a workflow needs to persist decisions or take action, keep its application state separate from governed analytical definitions. The first app remains a bounded read-only vertical slice; later examples add only justified capabilities.
- Equip a shared workshop so a fresh agent can complete an outcome-only work order from discoverable guidance, tools and examples. Separate product assets from shared engineering capabilities, support different workloads without duplicating authority, and make changes to shared conventions reviewable. Use bounded review-and-repair loops, evidence and human decision gates, then test whether a targeted workshop change helps.
- Run a small migration through discovery, reconciliation, approved planning and verified delivery. Reuse a shared asset across two models, keep unknowns and blocked work visible, and produce a codebase optimization proposal that enters the same planning process.
- Distinguish a plausible plan, a passing local check, deployed behavior and operational readiness. Recover from a failed run, compare release parity, identify an accountable owner and retain enough evidence for the next person to continue.

The journey grows from understanding one worker, to understanding the work, to equipping a workshop another worker can use, then coordinating repeatable delivery in a factory. Those are increases in understanding and responsibility, not a change from approachable storytelling to a glossary. Revisit technical concepts as their relationships grow, choosing examples suited to the new question. A skill supplies reusable guidance; a tool exposes a callable capability. A factory coordinates work through an environment; it is not another name for the repository or a promise of autonomy.

### Examples and practical assumptions

Choose the smallest familiar example that makes the guide's concept visible. Reuse an example across connected guides when continuity helps; choose a different one when it makes the next concept clearer. A single business scenario is not required across the collection. A reader should not need to learn an unrelated business definition to understand a model or agent.

For connected data engineering exercises, use a small synthetic dataset with named sources, agreed business definitions, explicit row meaning and time boundaries, and independently calculated answers. Include duplicates, missing keys, a late or corrected record, an empty period and restricted data where relevant. Settle the product's grain before Gold and express analytical calculations in the semantic model. Keep reference answers independent of the code or agent being checked.

The Work's examples assume organizer-supplied approved access and a prepared source or local fixtures. Do not require a learner to create identities, shortcuts, work orders or shared repositories before those concepts are introduced. Optional practice may use an existing work order as a simple desired result. The Workshop revisits the shortcut with a resettable target, an approved identity and a formal work order, then repeats it from the same baseline using skills and tools. Supply resets so comparisons start with equivalent state.

For the Factory's migration practice, supply a deployed training legacy model and a second model sharing a source, with upstream definitions, known answers and a resettable target. Reuse suitable assets introduced in The Work. Do not pretend a model built on the new platform is evidence about a legacy deployment. Use an inaccessible dependency to practice recording unknowns.

**Delivery assumptions:** Some local fixtures and rehearsal scripts exist, but the datasets, legacy baseline, expected answers, reset procedure, training identities and sandbox backlog are not established as a tested end-to-end exercise. Develop them with the first owning guide and reuse them where relevant. Each practical guide must state the needed permissions, environment, supported versions, expected result, reset/cleanup and stop condition. A worked trace is not a demonstrated hands-on outcome.

Fabric capacity, tenant enablement, source-specific identity support, approved MCP tooling, data-agent and Fabric Apps availability must be checked before declaring exercises runnable. Verify the actual source and identity path. Use the same canonical guide for book pages and live demonstrations.

## Carry a question across the parts

Give the reader something they can now understand and a reason to read on. The Worker ends with a small local agent assignment. The Work introduces the data engineering setting and follows data to an analytical experience. The Workshop returns to how another worker can reliably perform the work, and the Factory shows how many such jobs are coordinated. Revisit an idea when it has a new purpose; carry learning across the parts while choosing examples for the concept at hand.

## Earn the reader's attention

Ask **“So what?”** of each guide and of the assembled reading sequence:

- **Why care?** Name a recognizable puzzle, consequence or curiosity that makes the question worth attention.
- **What clicks?** Identify the relationship, mechanism or contrast the reader can now explain. Naming a term alone is insufficient.
- **What changes?** Say what the reader can now recognize, predict, decide or do. Understanding can be the payoff; an exercise or immediate workplace use is not required.

**For a foundational question, show how the parts work together and where the boundary lies.** Give the whole picture a clear first reading. Use the details to reward a closer look. When alternatives matter, hold the rest steady and show what changes in practice, including a benefit and a limit where the evidence supports them. A different color alone tells the reader very little.

For example, two aprons show that an agent can change harnesses. Show which project rules each harness passes to the same model and the reader can explain why the model might receive different instructions. That answers the original question without adding a troubleshooting exercise.

**When the question is about an outcome, trace it back to the evidence.** Follow one detail through the mechanism. Change or remove it. What result might surprise someone who knows the definition? Show why it follows and what the reader can now predict or decide.

Keep the explanation as simple as the question allows. Stay within what the evidence supports and say where the inference ends. A possibility can be useful without being inevitable. Leave the next guide its own question. Use this thinking inside the existing brief and prose. No separate exercise, benefits paragraph or new field is needed.

Challenge guide boundaries across neighboring pages. Combine explanations whose insight only arrives together; reshape definition-led pages around a useful question; split overloaded explanations; move or remove pages whose marginal contribution does not justify interrupting the journey. A combination needs a coherent new explanation, not concatenated prose. Preserve prerequisites and consequential distinctions. Fewer guides is not itself success.

Build editorial taste through comparisons with specific passages and actual artwork. Explain why one example reveals a consequence, another repeats an earlier insight, or a composition obscures a relationship. Preserve what the author has accepted. Keep a small set of reasoned comparisons in the current review record, distinguish author preferences from reviewer recommendations, and revise those judgments when reader evidence disagrees. The approved visual oracles remain authoritative for visual identity.

If the evidence is sound but the explanation stalls, the [editorial references](editorial-references.md) show how four authors handle a difficult step. Borrow a teaching choice when it helps, or keep what already works. The reader's question decides.

Use the [editorial outer loop](../.github/skills/draft-topic/SKILL.md#editorial-outer-loop) for topic, part or collection critique. Revisit it after a meaningful body of guides has changed, when production shows repeated editorial weakness, or when the author requests it. It does not add a whole-book gate to every guide.

## Make the actors visible

Distinguish the learner, model, agent runtime, tools and services. Describe what actually happens: the model proposes a call, the runtime invokes an available tool, and the learner can inspect its result. If an analogy helps, make its mapping and limits clear without repeating it throughout the guide.

## Research before writing

Establish the actual mechanism and evidence before choosing an explanation or artwork.

Match evidence to the claim: a product specification establishes supported behavior, a study establishes results under its conditions, and an engineering case study illustrates a practice. Neither analogy nor confident prose proves effectiveness. Use the [research procedure](../.github/skills/research-guide/SKILL.md) when evidence is missing or uncertain.

Keep citations close to the claims they support. Record findings and open questions in the guide’s sibling `research.md`. Link directly to evidence another guide already owns. Research used throughout a topic can live in that topic’s `research.md`. Maintain evidence independently of the guide, without creating a second content hierarchy. Distinguish published evidence, local observations, proposed exercises and our own engineering recommendations. Do not report a proposed experiment as observed. Exclude evidence notes from the published book and companion slides. Reuse sufficient existing research; do not make source collection a ceremony.

## Brief each guide once

Before drafting, answer four short questions. What does the reader already understand? What new insight do they need now, and why will it matter to them? What actual behavior, example or relationship should the illustration make visible? Which idea can wait? For a worked brief, see [guide 01.03](../book/01-the-worker/01-models-and-reasoning/09-giving-the-model-time-to-think/README.md).

| Field | Example for guide 01.03 |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What the reader can explain, predict or decide | When a model lacks a project detail, the reader can explain why giving it more time to think will still leave that detail missing. |
| Picture and supporting words | Compare reasoning effort on the same model and task; distinguish more computation from more information. No controlled experiment is required to explain this concept. |
| What waits | Context comes next. Tools and the agent loop follow. |

Before drawing, answer the guide's assigned question plainly from the research. Choose an illustrated explanation of the concept, mechanism, comparison or sequence. Preserve the original storybook style in the main teaching picture; interface screenshots support it below the illustration. A worked scenario is optional; the reader's question may already supply a concrete task. If the reader needs to recognize a control, trace a connection or interpret a run in the product, follow the [product capture guidance](visual-guide.md#product-captures). A familiar image can introduce a term in one line. Use words the reader already knows, or explain them where they first appear. If the guide invites the reader to try something, check that they have what they need to do it.

In guide 01.14, the sleeping cat introduces tokens. The reader then needs to decide how much of a report to paste. The whole report and the June section contain the evidence for the same question. The picture shows 100 tokens left for the answer in one case and 700 in the other. That gives the reader a reason to choose the June section. [See the worked illustration](https://github.com/databiker/the-way-we-build/blob/938687576d2fdda4288a326095b3b8e7665a5362/book/01-the-worker/01-models-and-reasoning/assets/01.14-what-is-a-token.png).

## Develop guides in place

Give each concept a numbered folder, `NN-slug/`. Its `README.md` opens with a plain title, stable guide ID and status. The folder prefix gives the reading position within its topic. When inserting or moving a guide, renumber the affected folders and index entries. Preserve existing guide IDs and choose an unused ID for a new concept. Move rather than duplicate files, update affected links, and reconcile any in-flight guide work. Use `python3 scripts/book.py --guide NN.NN` to resolve an existing work order by stable ID when its historical file link has moved. Embed the finished image from beside the README. Keep its guide-specific rebuild files in the optional `source/` directory. An outline can start with just the README and a research question.

Compose the explanation and artwork together. Use the supporting prose to help a first-time reader answer the title question in their own words. Repeat a key idea when that helps. Preserve useful evidence and exercises without requiring an exercise for every guide. A guide should answer one central question with a satisfying payoff; combine related ideas when they explain that answer together, and split when the explanation becomes too broad. Use the brief questions internally, not as repeated lesson-plan fields.

For a live-session adaptation, link directly to the canonical guide file and stable ID. Slide numbers may differ from book order; reconcile by ID and title. Keep delivery notes in the session rather than creating a second explanation.

## Topic and guide contracts

Use the [topic index](templates/topic.md), [guide](templates/guide.md) and [research note](templates/research.md) templates. The [root README](../README.md#work-on-the-book) defines file ownership. Topic indexes contain a concise scope and an ordered list of guide links; they do not repeat the guide content. Link shared practice from each guide that uses it.

Calibrate against the actual reference artwork linked from the [visual guide](visual-guide.md). Existing prose and vector prototypes are drafts, not automatic style standards. Begin with the reader's question and explain the real concept in plain language; make the answer visible and carry the insight into the next concept. Templates define structure, not rigid paragraph counts.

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
