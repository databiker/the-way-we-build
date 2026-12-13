# Review sources

The original files come from the pinned Git revisions below. Four K-Dense files have small local changes listed below. The [lesson workflow](../SKILL.md) selects relevant sections. For updates, compare the original at the new revision, check the license, copy the selected files unchanged and rerun the lesson tests. Compare each file with `git hash-object` against the source blob, then reapply only the changes still needed. Do not copy a root agent configuration, install a platform runtime or use external generation services for this workflow.

| Source | Files used locally | License |
| --- | --- | --- |
| [K-Dense Scientific Agent Skills](https://github.com/K-Dense-AI/claude-scientific-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/scientific-critical-thinking) | [Scientific Critical Thinking](../../scientific-critical-thinking/SKILL.md) and its references | [MIT](../../scientific-critical-thinking/LICENSE.md) |
| [K-Dense Peer Review](https://github.com/K-Dense-AI/claude-scientific-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/peer-review) | [Claim matrix](peer-review/assets/claim_evidence_matrix_template.csv), [validator](peer-review/scripts/validate_claim_evidence.py) and its [_common.py](peer-review/scripts/_common.py) dependency | [MIT](peer-review/LICENSE.md) |
| [GitHub Awesome Copilot](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/agents/technical-content-evaluator.agent.md) | [Technical Content Evaluator](awesome-copilot/technical-content-evaluator.agent.md) used as a reference. Its front matter selects a model and tools, so it stays outside the active agents directory. | [MIT](awesome-copilot/LICENSE) |
| [GitHub Skills Exercise Creator](https://github.com/skills/exercise-creator/tree/0cd52d0c2abc1296945258c2c662eb82a5e6b328/.github/skills/review-exercise) | [Review Exercise](../../review-exercise/SKILL.md) | [MIT](../../review-exercise/LICENSE) |
| [Anthropic Skill Creator](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator) | [Grader](skill-creator/agents/grader.md) and [schemas](skill-creator/references/schemas.md) | [Apache 2.0](skill-creator/LICENSE.txt) |

Read [Anthropic's reader testing stage](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md#stage-3-reader-testing) by reference. The original [curriculum review](https://github.com/databiker/the-way-we-build/blob/b4395d3b136d16ab827fb745b86710d36eef62a0/.github/skills/curriculum-review/SKILL.md) and [assessment](https://github.com/databiker/the-way-we-build/blob/68b5dcf26c29fdfb6c88544cf1c938960c45a770/.github/skills/assessment/SKILL.md) supply our reader isolation and retest procedure. The other experiments in those two branches are outside this integration.

## Local changes to K-Dense

The [unmodified import](https://github.com/databiker/the-way-we-build/commit/f9c76b7b9efc386ecf8c458d3ba36ce19feeebe9) preserves the original files for comparison.

- The [CSV reader](peer-review/scripts/_common.py) enables strict parsing. An unterminated quote could silently hide the next claim. The [regression test](../../../../scripts/test_lesson_review.py) reproduces it.
- The [appraisal skill](../../scientific-critical-thinking/SKILL.md) routes optional artwork to this project's illustration process. The upstream image generator is separate.
- The [design checklist](../../scientific-critical-thinking/references/experimental_design.md) follows [Kerr's definition of HARKing](https://pubmed.ncbi.nlm.nih.gov/15647155/). Presenting an exploratory hypothesis as prespecified is the concern.
- The [statistics reference](../../scientific-critical-thinking/references/statistical_pitfalls.md) removes a reversed stringency comparison. See [Cornell's example of overlapping intervals](https://cscu.cornell.edu/wp-content/uploads/ci.pdf).

The research method is described in [Scientific Agent Skills](https://doi.org/10.48550/arXiv.2609.00065).

## Curriculum mapping and instructional design

The [Coverage Audit](education-agent-skills/coverage-audit.md) and [Backwards Design Unit Planner](education-agent-skills/backwards-design-unit-planner.md) by Gareth Manning, copyright 2026, are reproduced unchanged under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) with the [upstream notice](education-agent-skills/LICENSE). They are references for the existing producer. Only the filenames changed. The two upstream files are pinned in [education-agent-skills](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1).

| Upstream path | Git blob |
| --- | --- |
| [Coverage Audit](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-alignment/coverage-audit/SKILL.md) | `25a098681a54b6ebd5e2efacc55bc4f9c0b485d7` |
| [Backwards Design Unit Planner](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/backwards-design-unit-planner/SKILL.md) | `b71799fc2a0e1b39f0fdb863fcfd492583d601d8` |

The [local handoff](../curriculum.md) applies the audit to source concepts and lesson evidence, replacing the statutory checklist with a source-derived inventory and the school band with lesson placement. The planning adaptation uses the adult reader and a short lesson. These instructional adaptations and the worked curriculum maps are shared under the same [CC BY-SA 4.0 terms](https://creativecommons.org/licenses/by-sa/4.0/). The original authors do not endorse this application.

We compared [SkillMedev’s course mapper](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/curriculum-mapper/SKILL.md) for term-level sequencing, [Vanderbilt’s objective decomposition](https://github.com/vanderbilt-data-science/knowledge-spaces/blob/08e7aef8dd32470f27fdc53a631e419ada0356b5/.claude/skills/decomposing-learning-objectives/SKILL.md) for cognitive depth and [Maksym Prokopov’s graph](https://github.com/mprokopov/teaching-skills/blob/793b1c695252dbe645470330efce5f982d10a626/course-skill-graph/SKILL.md) for hidden prerequisites. The two selected references together supply an explicit row for omissions, a reusable CSV format and an outcome-to-assessment check that fits the existing independent grading process. No external service or classroom calendar is required.

## Designing the engineering field guide

For [the whole book](../../../../curriculum/) we start one level above a subject. These files are planning references. They do not install plugins or authorize actions. The local copies use reference filenames. The worked examples omit one trailing blank line. The remaining texts are unchanged. Git blob prefixes identify the originals.

| Upstream at the reviewed revision | Local copy and license | Applied decision |
| --- | --- | --- |
| [Gareth Manning, Competency Unpacker](https://github.com/GarethManning/education-agent-skills/blob/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/competency-unpacker/SKILL.md) | [Unpacker](education-agent-skills/competency-unpacker.md) `24c86536` · [CC BY-SA 4.0](education-agent-skills/LICENSE) | Break the operator goal into observable decisions, prerequisites, plausible mistakes and levels of independence. |
| [Manning, Scope and Sequence Designer](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/scope-and-sequence-designer) | [Sequence](education-agent-skills/scope-and-sequence-designer.md) `c8562faf` and [examples](education-agent-skills/references/worked-examples.md) `b2031ed6` · [CC BY-SA 4.0](education-agent-skills/LICENSE) | Separate actual dependencies from teaching preferences. Start with a witnessed failure and return to it as the reader gains control. |
| [Maksym Prokopov, Course Skill Graph](https://github.com/mprokopov/teaching-skills/tree/793b1c695252dbe645470330efce5f982d10a626/course-skill-graph) | [Graph method](teaching-skills/course-skill-graph.md) `ff66aed9` · [MIT](teaching-skills/LICENSE) | Group assumptions, resources and checked tasks separately. Use dependency checks and concrete entry questions. The GitHub map uses Markdown instead of the optional HTML templates. |
| [GitHub Skills, Create Exercise Outline](https://github.com/skills/exercise-creator/tree/0cd52d0c2abc1296945258c2c662eb82a5e6b328/.github/skills/create-exercise-outline) and [author instructions](https://github.com/skills/exercise-creator/blob/0cd52d0c2abc1296945258c2c662eb82a5e6b328/.github/instructions/outline.instructions.md) | [Outline template](exercise-creator/skill-exercise-outline.md) `1bf7bc60` · [MIT](exercise-creator/LICENSE) | Carry the same repository through activities, events and grading checks. Pair it with [Review Exercise](../../review-exercise/SKILL.md). The exercises describe potential GitHub events. The local demonstration needs no live repo writes. |

[PBLWorks’ project design elements](https://www.pblworks.org/gold-standard/pbl-project-design) inform the maintainer question, the learner’s choice of approach, peer feedback, a revised submission and a handoff a second maintainer can use. This is a linked design reference. No PBLWorks files are redistributed. The GitHub outline provides the exercise structure that connects these principles to a real change.

We also examined [Vanderbilt’s objective decomposition](https://github.com/vanderbilt-data-science/knowledge-spaces/tree/08e7aef8dd32470f27fdc53a631e419ada0356b5/.claude/skills/decomposing-learning-objectives) and [SkillMedev’s course mapper](https://github.com/SkillMedev/skills/tree/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/curriculum-mapper). The selected combination fits a self-paced book with observable work, a small prerequisite graph and GitHub artifacts. It avoids a term calendar and a second taxonomy.

The adapted instructional materials in the book curriculum are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), with credit to Gareth Manning (2026) for the original educational methods. Changes include an adult engineering audience, chapter dependencies, a shared repository project and task-specific checks. The original authors do not endorse this application. The upstream MIT notices remain with the corresponding imports.
