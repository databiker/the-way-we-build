---
name: create-lesson
description: Turn a subject question or existing research into a sourced explanation, lesson plan, written lesson or illustrated chapter. Resume at the first changed input.
---

# From a question to a lesson

Keep one topic on one branch. The host performs the research, writing and judgment. The Python tools track revisions and assemble reviewed images. A request for a research report ends with research. A request for a complete lesson can proceed through the whole sequence. Keep single-image guide requests on the [guide route](../../../README.md#create-a-guide).

## Publication route

For a general publication, do not initialize the curriculum-specific controller. Reuse the research, synthesis, documentation and review skills. Keep a durable record in the issue or branch. At entry and exit of every stage apply the [golden rule](../../../README.md#why-this-book-exists): what understanding does this advance, and what decision follows? Carry the canonical intent and original question into each handoff except deliberately blinded evaluations. Record the consequential decision alongside the output, including any stop or reframe. Never add a stage solely to demonstrate alignment.

| Stage | Intent-driven decision |
| --- | --- |
| Discovery / commission | What missing understanding, new evidence or correction warrants this work? Check prior coverage and defer duplicates. Preserve broad questions. |
| Research | What evidence would actually advance that understanding? Use [methods](methods.md) according to uncertainty; record independent reports, unavailable tools and failed searches honestly. Do not predetermine the answer. |
| Synthesis | What is established, what is inferred, what remains unknown, and why does the distinction matter? Use [Knowledge Synthesis](../knowledge-synthesis/SKILL.md). Drop distractions, preserve contrary evidence. |
| Documentation | Use [Documentation Writer](../documentation-writer/SKILL.md). Define the subject and explain the actual mechanism first; make significance clear without forcing an example or narrowing the question. |
| Planning / visuals | Choose only structures and images that clarify the understanding established by evidence. Use the existing visual design and acceptance methods. |
| Review | Use the [publication editorial check](review.md#publication-editorial-check), source review and neutral fresh-reader check. Return to the earliest failed stage. |
| Delivery / feedback | Verify the accepted artifact and its sources; preserve limitations and evidence. Decide what the production experiment teaches about the factory itself. Do not merge or publish without approval. |

Stop at the requested deliverable. General publications do not need curriculum mappings, exercises or curriculum-specific validation. Structured lessons retain the controller and assessments below; apply the golden rule at every existing stage as well.

## Start or resume

Preserve the actual reader question. Use the [brief](book.md) to distinguish a request to understand a concept from a request to perform a task. Then choose the target in the [master map](../../../curriculum/map.csv). Run `python3 scripts/lesson_flow.py lessons/TOPIC init --target W2` once for a new topic, substituting its actual target. Use `status` to see the next action and paths. Edit flow.json to name the research reports or point to existing work. Paths are relative to that file. The [previous lesson two manifest](../../../experiments/context-engineering/lesson-02/flow.json) predates the book brief. Use init for new work.

After checking a stage, use `python3 scripts/lesson_flow.py lessons/TOPIC record STAGE`. A record says which files were used. It cannot establish that a claim is true or that somebody understood it. Recheck affected work before recording it again. Preserve a good existing output when the changed evidence still supports it. Never run a loop that blindly records every stage.

## Independent review

Use the [review handoffs](review.md) at the corresponding stages. Reserve the learning test before drafting, then review the research, the mechanism, the writing and the book sequence as each becomes available. Keep the test separate from production. Use fresh sessions for independent judgments.

## Follow the question

1. **brief** — Ask the book reviewer to challenge the operator decision, prerequisite and project check before research. Record reuse and scope in brief.md.
2. **question** — Lead with the reader question and include the assigned research question separately. Preserve the request, audience, prior knowledge and desired outcome. List the relationships the reader needs to understand. For a narrow task follow the actual procedure. Search existing coverage before commissioning work.
3. **research** — Assign a different uncertainty to each report. Start with primary evidence and trace a real example. Choose the [research methods](methods.md) that fit the question. Record sources, dates, observations, limitations and failed searches. One strong report can suffice.
4. **synthesis** — Read the reports together using [Knowledge Synthesis](../knowledge-synthesis/SKILL.md). Group by claim, count repeated citations once, surface disagreements and distinguish observations from inference. Trace pivotal claims to the originals. Return unresolved questions to research.
5. **documentation** — Give [Documentation Writer](../documentation-writer/SKILL.md) the question, synthesis and underlying evidence. Write the complete explanation before dividing it. Define terms, preserve limits and show why the distinctions change a decision. Check each claim against the evidence. Follow any requested outline approval. A reader asking for an explanation can stop here.
6. **curriculum** — Follow [the curriculum handoff](curriculum.md). Have the independent book reviewer extract requirements from the full explanation before reading the draft or example. Account for every disposition. Reserve assessment evidence for each current outcome before planning instruction. Run `record curriculum` and preserve that revision.
7. **plan** — Use `curriculum/design.md` for the backwards design sequence. Map the explanation to one lesson or a sequence. Give each lesson a question, prerequisites, evidence, a takeaway, a decision to test in a different setting and explicit omissions. Check for gaps, duplication and premature assumptions. Reuse existing material where it holds up. A document heading alone is no reason to create a lesson.
8. **lesson** — Write section.md for the selected lesson. For a concept, explain the mechanism first. Show the actual material and name the subject explicitly in the opening. Teach what the engineer can control and how to test it. Give one short example at the end. A longer investigation belongs in the evidence. Read it without the surrounding chapter. Check the opening answer, causal links, uncertainties and promised outcome against the plan. Have the book reviewer score the draft against the frozen inventory in `curriculum/coverage.csv`. Run `record lesson` and resolve partial or missing evidence before commissioning art.
9. **visuals** — For an illustrated edition, identify only relationships made clearer by a picture. Write visual-plan.md and placement.json alongside section.md. Follow the [brief format](../../../experiments/context-illustration-comparison/visual-plan.md) and [placement example](../../../experiments/context-illustration-comparison/placement.json). Give each illustration one teaching job. A text-only request ends at lesson.
10. **review** — Follow the [illustration controller](../../../experiments/context-illustration-comparison/controller.md) using the selected lesson directory. Review each figure separately. Assemble and give a fresh reader only the finished lesson. Compare their unaided explanation to the original question and the plan. Fix the earliest cause of a missed distinction. Keep that same reader for the [two application questions, separate grading and final checks](review.md#test-whether-the-idea-travels). Publication is separate.

For another lesson or a rewrite of a historical example, initialize a separate topic with its own target, brief, question, plan, curriculum and assessments. Reuse existing reports, synthesis and documentation by path when they support the new decision. Earlier examples retain their original evidence. Keep unfinished lessons visible in the plan.

## Website edition

For an illustrated web lesson, continue from the reviewed assembly through [the Option D publishing workflow](../storybook-site/SKILL.md). Render the checked lesson from Markdown. Keep browser observations and proposed fixes separate from reader evidence. Publishing to the public site still follows the repository's main-branch Pages workflow.
