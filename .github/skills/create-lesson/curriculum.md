# From an explanation to a lesson

First review [the engineering brief](book.md). Keep the original reader question in view. Extract the central explanation before scoring the usefulness of an example. A concept lesson may stand alone. When teaching a method, give the reader control over the very thing being taught. For context engineering, change the input a model receives and compare the responses.

Use [Gareth Manning’s coverage audit](references/education-agent-skills/coverage-audit.md) to compare two different inputs. The full explanation supplies requirements. The lesson supplies coverage. Use his [backwards design unit planner](references/education-agent-skills/backwards-design-unit-planner.md) to connect outcomes to evidence and teaching. The [pinned sources and terms](references/README.md) travel with the workflow. Use the adult reader and the chapter as the audience and scope.

## 1. Identify what might disappear

After documentation, give the book reviewer the question and full explanation first. Withhold the proposed lesson title, current exercise, previous verdicts and test. Identify consequential ideas, relationships, assumptions and limits. Ask which decision would change if the reader missed each. Check the rest of the chapter and existing guides for prerequisites and duplication **after** making this list. A heading is neither a requirement nor proof of coverage.

Write `curriculum/requirements.csv` with columns `id,source,objective,disposition,reason`. Cite a literal passage in the explanation and name an observable action for each ID. Use `here` for the current lesson, `prior` or `later` with a named destination, or `omit` with an explicit scope reason. Identify where the reader can acquire any necessary prerequisite. Challenge missing topics and convenient deferrals. Split an overloaded lesson explicitly. Keep the full inventory, including omissions, visible in review.

For a rerun, score the previous draft against that same inventory in `curriculum/baseline.csv` before rewriting it. Retain the original revision and any reader scores.

## 2. Decide what would count as learning

Give the independent assessor the question, explanation and accepted outcomes. Reserve the [three reader prompts and controls](review.md#test-whether-the-idea-travels) before the author drafts. Use a new situation that requires explaining the mechanism. Change one fact that should change the choice. Include a plausible shallow answer as a negative control. For each case add `objective_ids`, one list of IDs per expectation in order. A single action can demonstrate related concepts. Check that each link really demands the named understanding. Keep questions, keys and controls away from the producer and reader.

For each of the two application prompts add `prompt_cues` alongside `expectations`. Supply one exact excerpt from the prompt per expectation in order. The cue should invite the action or explanation without giving away the answer. Leave the unaided prompt neutral. Apply the [evidence guide](reader-evidence.md#before-writing). The reservation check verifies that each cue occurs in that question. The assessor must still decide whether the question fairly asks for the entire criterion.

Link the decision to a specific application expectation in the top-level `operator` field [as described in the brief workflow](book.md).

Run `record curriculum` and commit before production. If a goal changes, revisit the evidence and record a new reservation. A failed reader response cannot justify changing the key on the same trial.

## 3. Plan teaching and verify the draft

Write `curriculum/design.md` using the planner’s desired results, evidence, learning sequence and alignment check. Give the author only the public map, plan, explanation and sources. Connect each goal to something the reader will see or try. Check the plan against the source inventory before drafting.

After drafting, have an independent reviewer compare the full inventory to the prose. Use the audit’s six CSV columns in `curriculum/coverage.csv`. Copy each ID and objective, give a literal excerpt from the lesson in `covered_by`, the lesson in `bands`, and a justification in `notes`. Use `direct`, `partial`, `indirect` or `none`. Leave the excerpt blank for absent content. The reviewer must explain how the reader can perform the action. A keyword alone earns no direct match.

Run `record lesson` before commissioning illustrations. Incomplete coverage of a current outcome returns to the writer. Keep any missing evidence in the comparison. Recheck every changed section. Summarize counts by category and remaining gaps in the review. For a Markdown view run `python3 scripts/lesson_curriculum.py TOPIC` or append `--baseline` for the earlier draft.

After assembly, check what the same learner can do in another setting. Report **coverage**, **alignment** and **demonstrated understanding** separately. Identify the reader’s own attribution and whether they could apply the idea. Record volunteered uncertainty even if every expected answer is present. The script verifies matching rows, excerpts and assessment links. Reviewers still judge depth, completeness of the inventory and learner evidence.

[Worked comparison](../../../experiments/context-engineering/lesson-02/curriculum/)
