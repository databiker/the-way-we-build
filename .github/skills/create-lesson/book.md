# Commission a lesson for the engineering field guide

[Book and audience](../../../curriculum/) · [Master map](../../../curriculum/map.csv) · [Inventory](../../../curriculum/audit.md) · [Project](../../../curriculum/project/) · [Sources](references/README.md#designing-the-engineering-field-guide)

**Keep the reader’s question as the subject.** The [purpose of the book](../../../README.md#why-this-book-exists) explains why the subject matters. A reader asking how a concept works deserves a direct answer, even if the book’s long-term goal is to help them build a factory.

Write for a curious reader who can question a result and may never have written code or used Git. A reader’s background tells you what you can assume. Let the questions they ask decide what you teach. Start from [the reader’s own questions](https://github.com/databiker/the-way-we-build/issues/393). Record the point where they lost track of what was happening. Define each new term beside something they can inspect. For an unfamiliar activity, ask what the software supplied, what the model could choose, what a tool returned and what remains unknown. Give the reader a decision that changes the next run. Separate what they can influence from what they can enforce. An unexplained prerequisite belongs in the reading path.

Start with the first thing the reader notices. Follow the questions it raises far enough to explain what happens, why it works that way, where the differences matter and what the reader can try. Let one answer raise the next question. A list of examples can show the breadth of someone’s curiosity. Before building a whole lesson around one of them, take it out. Would the reader still find the explanation they came for? Keep technical depth, introduce the vocabulary along the way and let a new question have its own page when it needs room.

## 1 · Decide what kind of answer is needed

- **Concept or discipline.** Open with the mechanism. Identify the actual inputs and parts, and explicitly define the subject in the opening paragraphs. Teach the engineering choices and how to test them. For recurring agent work, distinguish the inputs that stay fixed, what changes per order, what the harness enforces and how the engineer will measure reliability across runs. Only then give one short example, drawn from the work being taught. Keep extended trials in supporting evidence.
- **Practice.** When the reader wants to perform a task, start with their actual job and the judgment it requires. Recover what they noticed and what the next run could do. Use the practice project when it fits the question.

Write the reader’s question before consulting the map. Ask the independent reviewer which concepts the reader must already know. If an example requires a second lesson in another field, replace it with a direct demonstration. An application can wait until the concept makes sense.

If no target fits a real engineering need, update the map before commissioning the lesson. Use the [Competency Unpacker](references/education-agent-skills/competency-unpacker.md) to write an observable decision, artifact, check and a misconception it should expose. Apply [Scope and Sequence](references/education-agent-skills/scope-and-sequence-designer.md) and the [prerequisite graph](references/teaching-skills/course-skill-graph.md). Enter only necessary earlier targets in `requires`. Put convenient ordering in the chapter narrative. Identify assumed skills and give readers a way to check or learn them. Keep the map and book diagram together.

## 2 · Review the brief before research

For example, preview a direct question about context and initialize a fresh topic. Run from the book root.

```sh
python3 scripts/factory_curriculum.py --brief W2
python3 scripts/lesson_flow.py lessons/your-topic init --target W2
```

The generated `brief.md` includes the assigned outcome and the earlier work it needs. Ask the independent book reviewer to append their rationale under “Why this belongs here”. Identify what to reuse, the operator’s consequential choice and what can wait. Keep reviewer findings separate from the author’s preferred solution. See [the opening](../../../curriculum/examples/O1.md) and [W2](../../../curriculum/examples/W2.md).

Use `record brief` after that review. In `question.md` include the reader question and research question from the brief verbatim, the actual reader problem and what evidence would change the decision. Add narrower questions as needed. Record `question` before researching. When a target changes, compare a fresh `--brief ID` with the saved brief, revise the rationale and question, and rerecord the affected stages. An unrelated change elsewhere in the map should leave a reviewed brief intact.

## 3 · Give the learner work to do

Use [GitHub’s exercise outline](references/exercise-creator/skill-exercise-outline.md) for a challenge. Name the starting state, the learner’s choice, the change they make, the event or evidence that advances the work, and the criterion for holding it. Let a fresh maintainer inspect it, request a revision and receive a corrected handoff. A concept lesson can use two messages in a chat. Keep the [project](../../../curriculum/project/) for questions that benefit from it. A supported conceptual page can feed that challenge without needing a new repository.

Continue through research, synthesis, documentation, the [source audit](curriculum.md) and [reserved assessment](review.md). The book target determines why to teach the subject. The source audit determines which distinctions must survive. Change the facts in a familiar setting in at least one of the two application prompts. In `reviews/evals.json`, add a top-level `operator` object alongside `evals`. Reserve a plain explanation of the reader’s question in the first prompt. Set `target` to the brief ID and `expectation` to the exact text of the most consequential criterion in prompt two or three. Keep the tests and their answers away from production. Map each expectation to its source outcomes as usual.

## 4 · Challenge the result

A [lesson about search](../../../experiments/context-engineering/lesson-02/curriculum/) passed all eleven original checks. A later draft made readers learn database design to understand context. Both experiences revealed the same gap. Readers could do well on the task we gave them while the original question went unanswered.

Book review covers all six questions below. Preserve the independent findings and action taken in `reviews/README.md`.

| Review | Concrete evidence |
| --- | --- |
| Strategic fit | Read the draft without its title or curriculum ID. What question does the draft answer? Compare this with the reader’s words. For a concept, ask for its meaning, how it works and one implication. For a practice, locate the engineer’s choice. For a concept, check the sequence before scoring the example. Does the explanation stand on its own with the example removed? Make the reader perform the skill they came to learn. A task that tests a different subject needs a rewrite. |
| Curriculum | Does the exercise require the assigned capability? Could a subject summary pass it? |
| Technical | Check the mechanism against primary evidence. Where useful, vary one input. Separate observations from illustrative cases. |
| Instruction | Can the reader explain a new instance and change course when one fact changes? |
| Illustration | Can a reader locate the deciding evidence from the image alone? |
| Continuity | What does the reader know coming in? Which natural question can they ask next? |

Use the [existing handoffs](review.md) for the source, practitioner, editor, book, illustration and reader reviews. If a technically complete draft leaves the operator’s choice unresolved, return to the brief. At final verification the controller reports the operator criterion separately, even when other checks pass. Use the [reader evidence guide](reader-evidence.md) to distinguish actual misconceptions, incomplete evidence, prior knowledge and questions the test never asked. Preserve recorded misses in historical results. The script checks paths, evidence links and exact text. It cannot decide whether a task actually teaches the intended behavior. An independent reviewer must make that judgment.

For single guides keep the existing issue template and illustration process. Add the guide’s primary target, disposition and evidence to the inventory in its PR. When updating an existing guide, revisit its row. Use a supporting reference when a topic supplies depth but needs no new core lesson. Run `python3 scripts/factory_curriculum.py` to check the map and inventory.

These instructional adaptations use [the credited sources and terms](references/README.md#designing-the-engineering-field-guide), including CC BY-SA 4.0 for the adaptation of Gareth Manning’s educational materials.
