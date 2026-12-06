# The Way We Build

An illustrated guide collection about modern data and analytics engineering in an agentic world, told through three connected acts.

**The worker.** A new engineer arrives at a small workshop. What does this worker know? What fits on their desk, what can they find in the filing cabinet, and which tools can they use? As we get to know the worker, we discover what makes a language model an agent and how to work with one.

**The work.** A business leader asks which customers are leaving. To answer, we follow the materials from their source through storage, processing, data architecture and business meaning to an experience the leader can trust. We discover what good engineering looks like, one concept at a time.

**The factory.** One successful job is not enough. How could other workers repeat it, share their work and improve the results? We equip a shared workshop, then organize repeatable processes for discovery, planning, execution and optimization. The human engineers remain responsible for what is built and whether it is good enough.

Each illustrated guide makes one part of this world understandable. Together they tell the story of how we move from working with a single agent to building a reliable system of engineering. Read them in sequence or return to an individual concept when you need it. The collection can support a book, presentations and independent reference.

## Read the book

Start at a chapter landing page to find its guide concepts, or read the collection in sequence. Stable guide IDs let you return to a concept, example or exercise. The chapter briefs own the planned scope; these existing chapter groups can be split as the guide collection grows.

### The worker and the first assignment

- [01 · The agent](chapters/01-the-agent/README.md)
- [02 · The Fabric world](chapters/02-the-fabric-world/README.md)
- [03 · The first work order and identity](chapters/03-work-orders-and-identity/README.md)
- [04 · Git and Azure DevOps](chapters/04-git-and-azure-devops/README.md)
- [05 · Tools, MCP and skills](chapters/05-tools-mcp-and-skills/README.md)
### The work

- [06 · Data engineering building blocks](chapters/06-data-engineering-building-blocks/README.md)
- [07 · Medallion architecture and products](chapters/07-medallion-architecture-and-products/README.md)
- [08 · Semantics](chapters/08-semantics/README.md)
- [09 · AI-ready data and agents](chapters/09-ai-ready-data-and-agents/README.md)
- [10 · Fabric Apps](chapters/10-fabric-apps/README.md)
### The factory

- [11 · The engineering workshop](chapters/11-the-engineering-workshop/README.md)
- [12 · The engineering factory](chapters/12-the-engineering-factory/README.md)
- [13 · The discovery factory](chapters/13-the-discovery-factory/README.md)
- [14 · The planning factory](chapters/14-the-planning-factory/README.md)
- [15 · The execution factory](chapters/15-the-execution-factory/README.md)
- [16 · The optimization factory](chapters/16-the-optimization-factory/README.md)
- [17 · Beyond the migration](chapters/17-beyond-the-migration/README.md)

## Work on the book

Start with the [guiding intent](docs/editorial-guide.md#guiding-intent) and the relevant chapter brief. The unit of production is one illustrated concept guide, developed with the [draft-section skill](.github/skills/draft-section/SKILL.md). Research, compose the picture and words together, render, review and refine. Establish an accepted guide before scaling the approach to a chapter or the collection. Use the existing planning and collection loops only when the assignment requires them.

| Location | Owns |
| --- | --- |
| Root `README.md` | Book navigation, shared authoring route and links to governing guidance. |
| `chapters/NN-slug/README.md` | Chapter-specific editorial intent: overview, outcome, ordered section briefs and transition. No general authoring rules. |
| `chapters/NN-slug/NN-section-slug/manuscript.md` | Canonical illustrated guides, stable IDs, supporting copy, visual assets or composition briefs, and purposeful examples and citations. |
| `chapters/NN-slug/NN-section-slug/research.md` | Optional, living evidence for the same section: findings, currency, limitations and open questions; create only when research exists. |
| `sessions/` | Facilitation, pacing and demonstrations linked to canonical lessons; create when needed. |

Preserve stable guide IDs and evidence. Compose the guide in place; refresh research independently. Do not create parallel outlines, section-level READMEs, empty research placeholders or a separate evidence inventory. Use the templates for structure, the guides for editorial and visual standards, and the skills for procedure. Do not copy these rules into chapter READMEs.

- [Editorial guide](docs/editorial-guide.md) — guiding intent, [reader and destination](docs/editorial-guide.md#reader-and-destination), practical assumptions, writing and teaching standards.
- [Visual guide](docs/visual-guide.md) — layout, illustration and publication checks.
- [Chapter template](docs/templates/chapter-overview.md) and [section template](docs/templates/section.md) — reusable authoring contracts.
- [Figma design workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH) — reusable visual layouts and design assets.
- [Design references](design/references/) — visual examples.
- [Copilot instructions](.github/copilot-instructions.md) — how to find the right source and work in this repository.

Run `python3 scripts/chapter_outline.py 1` from the repository root to read Chapter 1, or `python3 scripts/chapter_outline.py --list` to list chapters. Run `python3 scripts/chapter_outline.py --check` to validate chapter and section contracts, navigation, lesson IDs and relative links. Reading a chapter prints its overview and manuscripts, not research. The script follows the canonical Markdown indexes; it does not maintain a second lesson inventory.

### Maintain alignment

When changing an artifact, identify existing artifacts that depend on it. Assess whether the change affects their accuracy, scope, sequencing or consistency. Trace relationships through section briefs, stable lesson IDs and existing references.

Update directly affected artifacts within the assignment's scope. Report necessary follow-up work outside that scope, including the affected artifact and reason. Do not regenerate unaffected material, silently expand the assignment, or create a separate dependency or status inventory.

Material changes to reviewed content require renewed review. Return materially edited reviewed manuscripts to `Draft manuscript` and materially revised reviewed chapter plans to the appropriate draft status; report invalidated reviews of dependent artifacts not edited in this assignment. Use Git for history. Run the structural checker after navigation or file structure changes.

GitHub Actions also runs the existing checker on pushes and pull requests; it checks structure, not editorial or technical correctness.

### Book planning and review loop

Use this loop when planning or reassessing the whole book, or when a chapter exposes a gap that crosses chapter boundaries. A chapter can meet its brief while the book still lacks the depth needed to achieve its purpose.

1. **Ground the plan.** Read the [guiding intent](docs/editorial-guide.md#guiding-intent). Derive the audience, starting knowledge and what the reader should be able to build, explain and verify by the end. Record these specific learner outcomes in the editorial guide, marking unresolved assumptions. Preserve the governing intent while revising the plan; do not lower the destination to fit existing drafts.
2. **Audit and reshape.** Follow the book index through all chapter outcomes and section briefs; inspect manuscripts, exercises and evidence where needed to judge the plan. Challenge whether the briefs are sufficient. Check coverage and practical depth across Fabric engineering and agentic work, prerequisites, sequencing, repetition and the continuing example. Identify where the reader must move from recognizing a concept to applying it, making engineering decisions and checking results. Use existing [research](.github/skills/research-section/SKILL.md) for uncertain foundations and [chapter planning](.github/skills/draft-chapter/SKILL.md) to expand, split, combine or reorder material. Update the existing index, chapter briefs and affected canonical artifacts under the alignment rule; do not create a parallel outline or coverage tracker.
3. **Review and repeat.** Self-check, then obtain [fresh-context review](.github/skills/review-publication/SKILL.md#fresh-context-review) of the proposed book plan in the same work order. Review against the guiding intent and derived learner outcomes, including the adequacy of chapter outcomes. Resolve material findings through research or planning and return the revised plan for re-evaluation. Finish the plan when no material in-scope findings about intent alignment, coverage, depth or progression remain; report blockers and unverified assumptions in the existing handoff.
4. **Test through drafting.** Select a representative chapter whose development will test a material planning assumption. When drafting is in scope, run the existing [chapter manuscript loop](.github/skills/draft-chapter/SKILL.md#chapter-manuscript-loop) and feed structural findings back into this loop. For a plan-only assignment, name that next test and leave it pending. A reviewed plan is not evidence that its chapters are developed or its exercises work.

Hand off through the existing contribution and PR process, including the process improvement assessment below. A bounded chapter assignment reports broader planning gaps; it does not silently expand into a whole-book rewrite.

### Book manuscript loop

Use this existing loop only when a collection-level assignment calls for expansion after the individual guide experience has been accepted. Keep the work in one reviewable PR.

1. **Assess.** Read the [guiding intent and learner destination](docs/editorial-guide.md#guiding-intent), then follow the book index through chapter briefs, manuscripts, evidence and applicable reviews. Identify what still needs development or renewed review. Reuse sufficient work; route gaps in scope, depth or sequencing through the [book planning loop](#book-planning-and-review-loop).
2. **Develop and review in order.** Complete one illustrated guide at a time; do not batch unfinished guides. Use the [chapter manuscript loop](.github/skills/draft-chapter/SKILL.md#chapter-manuscript-loop) to finish and review each required chapter before moving to the next, resolving prerequisites at their source. Continue only within the assigned scope.
3. **Integrate, review and repeat.** Read the assembled manuscript as the learner, then obtain [fresh-context review](.github/skills/review-publication/SKILL.md#fresh-context-review) of the whole book, reusing applicable chapter reviews. Check progression from familiar mental models to advanced practice, cross-chapter prerequisites, transitions, terminology, continuing examples and whether the exercises support the learner destination. Route material findings back through chapter development or book planning, apply the [alignment rule](#maintain-alignment), and return affected material and its surrounding context for re-evaluation. Do not lower the intended outcome to fit the draft.
4. **Finish or report blockers.** Finish when every required chapter is developed and reviewed, the assembled book supports its guiding intent and learner outcomes, and no material in-scope findings remain. If blocked, continue independent work and report the blocker with readiness unresolved. Distinguish reviewed manuscripts, executed exercises and publication readiness; retain unverified assumptions and verification limits in the handoff.

Checkpoint coherent changes in Git. Before a context handoff, record the candidate commit, applicable review versions and dispositions, unresolved findings and next action in the existing work-order or PR handoff. Resume from that record and the canonical files without restarting completed work or requiring new chapter work orders.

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
| [Draft a chapter](.github/skills/draft-chapter/SKILL.md) | Create or reorganize the Planning Factory chapter overview and section plan. |
| [Research a section](.github/skills/research-section/SKILL.md) | Ground the desk and file drawer analogy in authoritative sources; identify its limits. |
| [Draft a section](.github/skills/draft-section/SKILL.md) | Compose and review the illustrated guide about a dependency graph. |
| [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) | Turn the door-latch lesson into a ten-minute comparison activity. |
| [Design an illustration](.github/skills/design-illustration/SKILL.md) | Brief an illustration of context as desk space. |
| [Transfer an image asset](.github/skills/transfer-image-asset/SKILL.md) | Commit an original ChatGPT-generated illustration without changing its bytes. |
| [Review a publication](.github/skills/review-publication/SKILL.md) | Check whether the learner has the prerequisites for this slide. |
