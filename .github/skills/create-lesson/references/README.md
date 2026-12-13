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
