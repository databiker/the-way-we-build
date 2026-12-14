# Commission a lesson for the engineering field guide

[Book and audience](../../../curriculum/) · [Master map](../../../curriculum/map.csv) · [Inventory](../../../curriculum/audit.md) · [Project](../../../curriculum/project/) · [Sources](references/README.md#designing-the-engineering-field-guide)

Start with [Why this book exists](../../../README.md#why-this-book-exists). Look for a moment when an engineer had to step in. Preserve what they saw and the judgment they contributed in the existing brief. If the example is hypothetical, say so. A foundational explanation can point ahead to the decision it makes possible.

A subject such as context engineering can support several decisions. Select the operation the reader will improve before commissioning new research. A request for standalone research can still end with a report. The two previous context lessons remain runnable examples of earlier workflows.

## 1 · Reconstruct the intervention first

Before opening the map, write down what the engineer would actually say to a colleague. Include the action they interrupted and who would feel the consequences. For a topic-only request, use a concrete, clearly invented scene. Look for the small distinction an experienced person takes for granted. A useful test is to ask what they would check if the names and details changed tomorrow.

For example, “Use SalesLines” rescues one migration. “What does a row mean, and who else is working on it?” helps with the next migration. Match each contribution with an existing source, tool, check or human owner. Try changing one decisive fact. If the recommendation stays the same, look for the missing decision or explain why the invariant matters.

Phrase the reader’s question in their own words. Remove the topic label. Would the question still matter to this engineer? Let that question choose the map entry, opening scene and research need. Keep the book project for transfer when another case captures the work better.

Give a book reviewer the product goal, user problem and expected operator action first. Have them state what evidence would justify a change, then examine the map, existing guides, prior chapter and project. Decide whether to reuse a case, combine overlapping material, adapt it to an engineering decision or keep it as reference. A useful report can remain in research without taking a chapter slot.

If no target fits a real engineering need, update the map before commissioning the lesson. Use the [Competency Unpacker](references/education-agent-skills/competency-unpacker.md) to write an observable decision, artifact, check and a misconception it should expose. Apply [Scope and Sequence](references/education-agent-skills/scope-and-sequence-designer.md) and the [prerequisite graph](references/teaching-skills/course-skill-graph.md). Enter only necessary earlier targets in `requires`. Put convenient ordering in the chapter narrative. Identify assumed skills and give readers a way to check or learn them. Keep the map and book diagram together.

## 2 · Review the brief before research

For example, preview the decision about a proposed table and initialize a fresh topic. Run from the book root.

```sh
python3 scripts/factory_curriculum.py --brief W2
python3 scripts/lesson_flow.py lessons/missing-rule init --target W2
```

Fill in the four field questions in the generated `brief.md` using that scene. The generated outline also identifies the assigned outcome and earlier work. Ask the independent book reviewer to append their rationale under “Why this belongs here”. Identify what to reuse, the operator’s consequential choice and what can wait. Keep reviewer findings separate from the author’s preferred solution. See [the opening](../../../curriculum/examples/O1.md) and [W2](../../../curriculum/examples/W2.md).

Use `record brief` after that review. In `question.md` include both the reader question and the research question from the brief verbatim, the actual reader problem and what evidence would change the decision. Add narrower questions as needed. Record `question` before researching. When a target changes, compare a fresh `--brief ID` with the saved brief, revise the rationale and question, and rerecord the affected stages. An unrelated change elsewhere in the map should leave a reviewed brief intact.

## 3 · Give the learner work to do

Use [GitHub’s exercise outline](references/exercise-creator/skill-exercise-outline.md) for a challenge. Name the starting state, the learner’s choice, the change they make, the event or evidence that advances the work, and the criterion for holding it. Let a fresh maintainer inspect it, request a revision and receive a corrected handoff. Choose the clearest case. Connect it to the [project](../../../curriculum/project/) through either the opening or a transfer exercise. A supported conceptual page can feed that challenge without needing a new repository.

Continue through research, synthesis, documentation, the [source audit](curriculum.md) and [reserved assessment](review.md). The book target determines why to teach the subject. The source audit determines which distinctions must survive. Ask about a new engineering situation in at least one of the two application prompts. In `reviews/evals.json`, add a top-level `operator` object alongside `evals`. Set `target` to the brief ID, `why` to an exact criterion from the unaided explanation about the engineer’s contribution, and `expectation` to the exact text of the most consequential criterion in prompt two or three. Keep the tests and their answers away from production. Map each expectation to its source outcomes as usual.

## 4 · Challenge the result

We learned this while making the book. A [lesson about search](../../../experiments/context-engineering/lesson-02/curriculum/) passed all eleven of its original checks. We still had to ask what an engineer could do differently. In [the revised brief](../../../curriculum/examples/W2.md), the reader has to decide whether to repair a lookup, change which evidence reaches the worker, add a test or ask for a missing record. Matching the wording of a brief cannot make that judgment for the reviewer.

Book review covers all six questions below. Preserve the independent findings and action taken in `reviews/README.md`.

| Review | Concrete evidence |
| --- | --- |
| Strategic fit | Read the draft without its title or curriculum ID. Where did the engineer’s judgment matter? What could the reader change for the next run, or deliberately leave to a person? Point to the passage that teaches that choice. |
| Curriculum | Does the project check require the assigned capability? Could a subject summary pass it? |
| Technical | What happens in a real trace or local reproduction when one input changes? Separate observations from illustrative cases. |
| Instruction | Can a fresh reader act on a new incident and change course when the record changes? |
| Illustration | Can a reader locate the deciding evidence from the image alone? |
| Continuity | Which earlier artifact was required and which later maintainer can use this output? |

Use the [existing handoffs](review.md) for the source, practitioner, editor, book, illustration and reader reviews. If a technically complete draft leaves the operator’s choice unresolved, return to the brief. At final verification the controller reports the unaided purpose and the application separately, even when other checks pass. A recorded miss must remain visible. The script checks paths, evidence links and exact text. It cannot decide whether a task actually teaches the intended behavior. An independent reviewer must make that judgment.

For single guides keep the existing issue template and illustration process. Add the guide’s primary target, disposition and evidence to the inventory in its PR. When updating an existing guide, revisit its row. Use a supporting reference when a topic supplies depth but needs no new core lesson. Run `python3 scripts/factory_curriculum.py` to check the map and inventory.

These instructional adaptations use [the credited sources and terms](references/README.md#designing-the-engineering-field-guide), including CC BY-SA 4.0 for the adaptation of Gareth Manning’s educational materials.
