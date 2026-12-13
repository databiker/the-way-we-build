# Run a lesson batch

The Python controller owns the queue, review records and assembly. A host with agent and image tools dispatches the workers and judges their responses. Running Python alone does not call a model. This experiment checkpoints each figure in the same branch as its lesson. It creates no tracker issues and never merges.

Run from the repository root with Python 3.10 or later.

```sh
lesson=experiments/context-illustration-comparison
python3 scripts/lesson_batch.py "$lesson" dispatch --limit 2
```

## Inputs

- Keep the written lesson in `section.md` and the visual plan in `visual-plan.md`. Each brief starts with a numbered level-two heading and includes a **Filename** field with a backtick-quoted PNG basename beginning with the two-digit order number.
- [Placement settings](placement.json) map each order to the next unique level-two heading in the lesson. Use `asset` for an existing revised filename, `continuity` for a shared fact, and `remove_mermaid` to replace one existing chart in the preceding section. Heading order must match the plan.
- Each worker owns only its output PNG and its directory under `illustrated-lesson/work/`. Run one controller at a time. The limit bounds outstanding jobs returned by one dispatch.

## Host procedure

1. Run dispatch. For each **illustrate** line, give a separate worker only the emitted brief, [project design language](../../design/README.md), [visual guidance](../../docs/visual-guide.md) and chosen originals. Use [information design](https://github.com/databiker/the-way-we-build/blob/55d8e12009cf22bb9752f81caa4bfba718f5ed48/.github/skills/infographic-design/SKILL.md) for planning and critique, then the repository illustrator. Save exact generation instructions as `prompt.txt` in that order's directory. Preserve the original PNG. Record reference paths and revisions in the batch handoff.
2. Wait for active workers before dispatching again. A PNG already on disk routes to **review**. Record its SHA-256 before review. Give a fresh reader only the PNG and ask “In your own words, what’s happening here, and what would you take away from it?” Give a separate [design critic](https://github.com/databiker/the-way-we-build/blob/55d8e12009cf22bb9752f81caa4bfba718f5ed48/.github/skills/design-critique/SKILL.md) the image, brief and references. Inspect at phone width too. Save the independent results as `reader.md` and `critique.md` beside the brief.
3. Compare the reader's answer to the purpose in the brief. For a miss or material critique, archive the candidate, prompt and reviews together in the work directory. Have the original illustrator revise using the feedback. Repeat both reviews on the new bytes. Stop and flag unresolved problems. Never approve on the strength of file existence.
4. For a pass, run the acceptance command below with the reviewed hash, descriptive alt text and a specific reason. Save the work directory and asset together in git. Rerun dispatch after interruption. It skips verified approvals and reports changes to a reviewed figure, brief or review. To reopen one, archive its work directory and PNG first. Do not reuse the old approval.
5. Assemble only after every order passes. Give a fresh reader the assembled README and its referenced PNGs alone. Ask for their main takeaway and anything unclear. Save their words to `illustrated-lesson/lesson-reader.md`. Compare with the lesson's opening question. Keep the fingerprint printed by `assemble` for `finish`. It covers the Markdown and the images in reading order. If either changes, repeat assembly and the reading before finishing. Recheck before delivery.

```sh
python3 scripts/lesson_batch.py "$lesson" accept "$order" "$reviewed_sha256" "$alt" "$reason" --caption "$caption"
python3 scripts/lesson_batch.py "$lesson" assemble
# Pause for the independent lesson reading.
python3 scripts/lesson_batch.py "$lesson" finish "$assembled_sha256"
python3 scripts/lesson_batch.py "$lesson" check
python3 scripts/test_lesson_batch.py
```

## This run

Order 01 reused the [accepted revision and its existing review](illustrated-lesson/review.md). The second brief carries the first figure’s booking rule. Its references were the [desk](../../design/objects/desk.png) and [model](../../design/objects/model.png), in that order. The third used the desk alone. All reference images came from commit `866a8b8a35a40e64bd96d982eb8b2bb685879f57`. The second caption clarifies that the lookup tool initially appears as a description. The original text and three diagnostic questions remain intact.

[Read the assembled lesson](illustrated-lesson/) · [Fresh reader](illustrated-lesson/lesson-reader.md) · [Order 02](illustrated-lesson/work/02/) · [Order 03](illustrated-lesson/work/03/)

### Offline reading copy

From the experiment directory, with Pandoc 3 installed, run the following to embed the original illustrations and stylesheet in one browser-readable file.

```sh
cd illustrated-lesson
pandoc README.md -f gfm -t html5 -s --embed-resources --css=../reading.css --metadata lang=en --metadata pagetitle="What does a language model know right now?" -o /tmp/illustrated-lesson.html
```
