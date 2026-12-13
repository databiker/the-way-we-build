# Rebuild a subject independently

Use this route for a fresh trial or an explicit request to start from scratch. Keep the previous draft intact. The production team gets a clean assignment even when the coordinator has seen previous work.

## Separate the inputs

1. Record the verbatim request, audience, workflow revision, base revision and allowed inputs. Use fresh sessions without inherited history. Provide generic instructions. At illustration time use the shared visual identity specimen plus original individual assets. Keep finished guides out of generation. Remove examples and links that expose prior solutions. Keep generated pages, prior prompts, cases, exercises, tests, feedback, outlines and PRs out of production. Override catalog lookup and reuse for this run. If you cannot isolate context, disclose it before claiming a blind result.
2. Reserve independent questions on the subject’s relationships and limits for a broad introduction, or an application task for a procedure. Add a changed-condition probe in a separate context before production. Accept an explanation, distinction or prediction as observable evidence where appropriate. Score the capabilities separately. Keep any expected length, past decomposition and prior assessment examples out of the production packet. Hide the task and rubric from authors and the expected verdicts from reviewers. Include at least one plausible incomplete response and a successful one. Have the grader attempt both without seeing the key. If it misses a control, inspect the ambiguity and retest before relying on it.
3. Ask two independent investigators to explore the same request. For a subject, use distinct lines of inquiry from the new map and check for overlapping evidence. For a procedure, trace the mechanism and attempt a real implementation. Each selects their own sources. Keep internal test cases separate from the teaching plan. Keep proposals separate until both are saved.

## Isolate the explanation

For a text checkpoint pass the question, audience, generic process and independent research only. Use a fresh author without inherited context. Include the full generic direct-answer guidance, including the instruction to avoid a running premise. Check that this survives packet preparation. Exclude earlier explanations, example choices, outlines and design files. Freeze the text before comparison. Record exactly what the author saw. At this checkpoint run text readings and stop before any publishing decisions.

## Run the loops

Follow [the guide workflow](create-guide.md#understand-the-subject) using only new evidence. For a subject, ask a curious learner about missing connections before testing use. For a task, ask where the learner got stuck. Investigate and retry. Compare proposals against the same learning goal. Record the trade-off and decide scope from scratch. At a text checkpoint, give the author only the isolated writing packet described above. Save the initial text before learner feedback. Design inputs apply only to later visual production.

Run page readings and a collection reading where applicable. Capture unaided answers before revealing application tasks. Preserve the first artifact and first result before a retry. If the held-out task itself becomes a teaching example, retire it and disclose the change. Only compare with earlier work after freezing the new material. Compare material on a common test with separate readers when making comparative claims.

## Keep an execution record

Use the PR or a linked run record. Include inputs and excluded material, independent proposals, learner questions, decisions, corrections, retests, asset hashes and unresolved limitations. Mark each check passed, failed or pending with concrete evidence. For repeated work, keep a reusable test with its rubric outside the production packet. After the trial, identify one change that evidence supports and one check that could disprove it on another subject. Inspect the next diff before promoting a workflow change.

Use a separate branch for comparison. Do not merge competing drafts or publish automatically.

## Check the grading controls

Create a private JSON key containing `prompt`, `rubric`, an array of distinct `responses` and a parallel `expected` array of lowercase pass or fail verdicts. Use the [control checker](../scripts/check_eval_controls.py) to project only the public fields into a packet. Read it for accidental clues before sharing it with a fresh grader. Keep the key outside the grader’s working materials.

```sh
python3 scripts/check_eval_controls.py key.json > packet.json
python3 scripts/check_eval_controls.py key.json --verdicts decisions.json
```

Write the reviewer’s independent verdicts as an array in packet order. An exit code of 1 reports a disagreement. The checker validates agreement with your key. It cannot establish that the key is right or that the grader generalizes.

## Keep the subject central

Pass the original question and audience without prescribing a storyline, example, exercise or length. Test application independently after production.
