# The Way We Build

An illustrated guide collection about modern data and analytics engineering in an agentic world, told through four connected parts.

**The worker.** Meet a new engineer. What do they know, what fits on their desk, what can they find in the filing cabinet, and how do tools make them an agent?

**The work.** A business leader asks which customers are leaving. Follow the materials from their source through storage, processing, architecture and business meaning to an experience the leader can trust.

**The workshop.** Equip the shared engineering environment with discoverable knowledge, work orders, instructions, tools, skills, permissions and safeguards so another worker can reliably do the same work.

**The factory.** Coordinate repeatable discovery, planning, execution and optimization through the workshop. Use evidence and feedback to improve the system; people remain accountable for the work and its outcomes.

Each illustrated guide makes one concept intuitive. Read the story in order or return to an individual guide when you need it. The same collection supports a book, presentations and reference.

## Read the book

- [I · The Worker](book/01-the-worker/README.md) — Who is doing the work?
- [II · The Work](book/02-the-work/README.md) — What are we building?
- [III · The Workshop](book/03-the-workshop/README.md) — How do we equip the worker to succeed?
- [IV · The Factory](book/04-the-factory/README.md) — How do we make good work repeatable at scale?

Follow a part to its ordered topics, then directly to the individual illustrated guides. Guide IDs are stable identifiers, not reading-order numbers. An outline is planned coverage, not a completed illustrated guide.

## Work on the book

Start with the [guiding intent](docs/editorial-guide.md#guiding-intent) and the relevant topic. The unit of production is one illustrated guide, developed with the [draft-guide skill](.github/skills/draft-guide/SKILL.md). Research, compose the picture and words together, render, review and refine. Complete a guide before scaling to a topic or the collection.

| Location | Owns |
| --- | --- |
| Root README | Four-part narrative and entry points. |
| `book/NN-part/README.md` | Ordered topics within that part. |
| `book/NN-part/NN-topic/README.md` | Topic scope and ordered links directly to guides. |
| `book/NN-part/NN-topic/NN.NN-slug.md` | One canonical illustrated guide, stable ID, status, copy, artwork links and purposeful examples. |
| Topic `assets/`, `research/`, `practice/` | Artwork, optional living evidence, and shared exercises or fixtures; link from the guide that uses them. Evidence and practice can serve several guides without duplication. |
| `sessions/` | Facilitation, pacing and demonstrations linked to canonical guides; create when needed. |

Do not introduce a separate section or manuscript hierarchy, duplicate an existing guide, renumber existing IDs, or create empty asset or evidence placeholders. The index defines reading order; the ID identifies the concept. Use the templates for structure, the guides for editorial and visual standards, and the skills for procedure.

- [Editorial guide](docs/editorial-guide.md) — guiding intent, reader and destination, practical assumptions and teaching standards.
- [Visual guide](docs/visual-guide.md) — fixed visual oracles, illustration and publication checks.
- [Topic template](docs/templates/topic.md) and [guide template](docs/templates/guide.md).
- [Figma design workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH) — reusable visual layouts and design assets.
- [Design references](design/references/) — approved visual references.
- [Copilot instructions](.github/copilot-instructions.md) — how to discover and contribute to the collection.

Run `python3 scripts/book.py --list` for ordered parts, topics and guides, `python3 scripts/book.py --guide 02.09` to read an individual guide, or `python3 scripts/book.py --check` to validate structure, navigation, stable IDs and relative links. CI runs the same structural check; it does not establish editorial, visual or technical correctness.

### Maintain alignment

When changing an artifact, identify existing artifacts that depend on it. Assess whether the change affects their accuracy, scope, sequencing or consistency. Trace relationships through guide briefs, stable guide IDs and existing references.

Update directly affected artifacts within the assignment's scope. Report necessary follow-up work outside that scope, including the affected artifact and reason. Do not regenerate unaffected material, silently expand the assignment, or create a separate dependency or status inventory.

Material changes to reviewed content require renewed review. Return materially edited reviewed guides to `Draft manuscript` and materially revised reviewed topic plans to the appropriate draft status; report invalidated reviews of dependent artifacts not edited in this assignment. Use Git for history. Run the structural checker after navigation or file structure changes.

GitHub Actions also runs the existing checker on pushes and pull requests; it checks structure, not editorial or technical correctness.

### Book planning and review loop

Use this loop when planning or reassessing the whole book, or when a topic exposes a gap that crosses topic boundaries. A topic can meet its brief while the book still lacks the depth needed to achieve its purpose.

1. **Ground the plan.** Read the [guiding intent](docs/editorial-guide.md#guiding-intent). Derive the audience, starting knowledge and what the reader should be able to build, explain and verify by the end. Record these specific learner outcomes in the editorial guide, marking unresolved assumptions. Preserve the governing intent while revising the plan; do not lower the destination to fit existing drafts.
2. **Audit and reshape.** Follow the book index through all topic outcomes and guide briefs; inspect manuscripts, exercises and evidence where needed to judge the plan. Challenge whether the briefs are sufficient. Check coverage and practical depth across Fabric engineering and agentic work, prerequisites, sequencing, repetition and the continuing example. Identify where the reader must move from recognizing a concept to applying it, making engineering decisions and checking results. Use existing [research](.github/skills/research-guide/SKILL.md) for uncertain foundations and [topic planning](.github/skills/draft-topic/SKILL.md) to expand, split, combine or reorder material. Update the existing index, topic briefs and affected canonical artifacts under the alignment rule; do not create a parallel outline or coverage tracker.
3. **Review and repeat.** Self-check, then obtain [fresh-context review](.github/skills/review-publication/SKILL.md#fresh-context-review) of the proposed book plan in the same work order. Review against the guiding intent and derived learner outcomes, including the adequacy of topic outcomes. Resolve material findings through research or planning and return the revised plan for re-evaluation. Finish the plan when no material in-scope findings about intent alignment, coverage, depth or progression remain; report blockers and unverified assumptions in the existing handoff.
4. **Test through drafting.** Select a representative topic whose development will test a material planning assumption. When drafting is in scope, run the existing [topic development loop](.github/skills/draft-topic/SKILL.md#topic-development-loop) and feed structural findings back into this loop. For a plan-only assignment, name that next test and leave it pending. A reviewed plan is not evidence that its topics are developed or its exercises work.

Hand off through the existing contribution and PR process, including the process improvement assessment below. A bounded topic assignment reports broader planning gaps; it does not silently expand into a whole-book rewrite.

### Book manuscript loop

Use this existing loop only when a collection-level assignment calls for expansion after the individual guide experience has been accepted. Keep the work in one reviewable PR.

1. **Assess.** Read the [guiding intent and learner destination](docs/editorial-guide.md#guiding-intent), then follow the book index through topic briefs, manuscripts, evidence and applicable reviews. Identify what still needs development or renewed review. Reuse sufficient work; route gaps in scope, depth or sequencing through the [book planning loop](#book-planning-and-review-loop).
2. **Develop and review in order.** Complete one illustrated guide at a time; do not batch unfinished guides. Use the [topic development loop](.github/skills/draft-topic/SKILL.md#topic-development-loop) to finish and review each required topic before moving to the next, resolving prerequisites at their source. Continue only within the assigned scope.
3. **Integrate, review and repeat.** Read the assembled manuscript as the learner, then obtain [fresh-context review](.github/skills/review-publication/SKILL.md#fresh-context-review) of the whole book, reusing applicable topic reviews. Check progression from familiar mental models to advanced practice, cross-topic prerequisites, transitions, terminology, continuing examples and whether the exercises support the learner destination. Route material findings back through topic development or book planning, apply the [alignment rule](#maintain-alignment), and return affected material and its surrounding context for re-evaluation. Do not lower the intended outcome to fit the draft.
4. **Finish or report blockers.** Finish when every required topic is developed and reviewed, the assembled book supports its guiding intent and learner outcomes, and no material in-scope findings remain. If blocked, continue independent work and report the blocker with readiness unresolved. Distinguish reviewed guides, executed exercises and publication readiness; retain unverified assumptions and verification limits in the handoff.

Checkpoint coherent changes in Git. Before a context handoff, record the candidate commit, applicable review versions and dispositions, unresolved findings and next action in the existing work-order or PR handoff. Resume from that record and the canonical files without restarting completed work or requiring new topic work orders.

Hand off through the existing [contribution instructions](.github/copilot-instructions.md) and [PR template](.github/pull_request_template.md), including the process improvement assessment below. Human merge approval remains required.

### Process improvement loop

Evaluate the process at each work-order handoff, separately from judging the deliverable. Reuse the run's evidence and existing PR or work-order handoff; do not create another status or evidence inventory.

1. **Inspect and diagnose.** Identify missing guidance, user interventions, improvisation and unnecessary instruction or repeated work. Cite an observed example and distinguish work-order, repository, tooling and execution causes. Expected external research is not missing repository guidance. Check relevant recent changes to the procedures used for expectations awaiting a fresh run.
2. **Decide.** Record the finding and its evidence under **Limitations and follow-up**, or record **No change needed**. One failure does not automatically justify another instruction; preserve the deliverable's acceptance and review criteria.
3. **Improve proportionately.** Propose the smallest justified fix in the existing instruction, procedure, example or check. Keep related improvements together in the existing work order and PR when practical; use the existing contribution and review safeguards. Report out-of-scope work as follow-up; do not delay a ready deliverable for optional improvements.
4. **Verify through use.** In a process-change PR's **Validation**, name the observable improvement expected from a fresh relevant work order. Mark it untested until that run occurs. In that later run's handoff, link the change and record whether it resolved the problem or added friction; use that evidence to retain, revise or remove it. If no relevant run or sufficient evidence exists, leave the expectation pending rather than claim success.

## Recurring authoring work

| Skill | Example request |
| --- | --- |
| [Draft a topic](.github/skills/draft-topic/SKILL.md) | Create or reorganize the Planning Factory topic overview and guide plan. |
| [Research a guide](.github/skills/research-guide/SKILL.md) | Ground the desk and file drawer analogy in authoritative sources; identify its limits. |
| [Draft a guide](.github/skills/draft-guide/SKILL.md) | Compose and review the illustrated guide about a dependency graph. |
| [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) | Turn the door-latch guide into a ten-minute comparison activity. |
| [Design an illustration](.github/skills/design-illustration/SKILL.md) | Brief an illustration of context as desk space. |
| [Transfer an image asset](.github/skills/transfer-image-asset/SKILL.md) | Commit an original ChatGPT-generated illustration without changing its bytes. |
| [Review a publication](.github/skills/review-publication/SKILL.md) | Check whether the learner has the prerequisites for this slide. |
