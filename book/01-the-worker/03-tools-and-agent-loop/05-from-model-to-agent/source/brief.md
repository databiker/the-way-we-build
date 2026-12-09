# Illustration brief · 01.08

Work order [#76](https://github.com/databiker/the-way-we-build/issues/76), parent [#196](https://github.com/databiker/the-way-we-build/issues/196). Canonical path resolved with `python3 scripts/book.py --guide 01.08`; base `eb3ad9838eaa826191beb40d776e67bd6564951b`, branch `work-order-76-model-to-agent`.

The reader already understands models, context, tool calls and returned observations. They should now explain why a model's suggested repair differs from an agent using tools to act, receive results and choose another action. The picture must make the call-and-return relationship visible and show one failure changing the next choice. Planning, detailed stopping rules, autonomy settings and subagents wait.

Plain answer: an agent combines a model, coordinating runtime and tools; the runtime invokes calls within permissions and returns results to the model as context. The model can then choose another call, ask or report. A loop makes correction possible, not guaranteed. Evidence and scope limits are in [research.md](../research.md).

## Production and references

Built-in image generation produced a complete original flattened PNG using actual local reference files `design/references/reasoning-effort-slide.webp` (master identity) and `design/references/parquet-slide.png` (technical composition). All three approved originals were opened before composition, including `design/references/data-lake-slide.webp`. Oracle revision `3976dc261979d320a66e569eddbff72b856e1c18` is unchanged at the base.

| Original oracle | Git blob |
| --- | --- |
| reasoning-effort-slide.webp | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` |
| parquet-slide.png | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` |
| data-lake-slide.webp | `00731137b50f0be68e1a4383d9bcbe93923b9c49` |

The [generation prompt](prompt.txt) contains the supported answer, composition and exact requested labels. No screenshots or editable-layer claim. No separate diagram/components were assembled. The generated picture adds an audience kicker and a character matching the master; neither changes its facts.

## Original-byte checkpoint

Before staging, [work-order checkpoint](https://github.com/databiker/the-way-we-build/issues/76#issuecomment-7528502112) recorded:

- Source `/workspace/scratch/e0cbb239f483/generated_images/exec-50996e1c-16b4-4729-b66e-13c9ec35982c.png`.
- PNG, 1672 × 941, 2,555,247 bytes.
- Expected blob `9f9a9b996a88661e2d196abf76c38fd07cb67669`.
- SHA-256 `4b55cd801fda16196c992f04c14a6fabac5236c50c1fed06bba6e471ca7f7219`.
- Destination `book/01-the-worker/03-tools-and-agent-loop/05-from-model-to-agent/01.08-model-to-agent.png` on `work-order-76-model-to-agent`.

The original is locally accessible and copied without conversion; no Drive bridge/staging copy or cleanup is needed. Publication commit/path verification is recorded in the PR/work-order handoff.

## Author inspection and review boundary

Opened the actual generated image and compared it with the three originals. Upper arrows run model → runtime → tools; lower arrows return tools → runtime → model. Every rendered role, arrow label, task and ticket agrees with the brief. The failure-to-next-choice tickets visibly teach adaptation. Central characters, wood, paper, gate and instruments have the storybook treatment; restrained surroundings, owl, serif hierarchy and scroll match the originals. The integrated Markdown points to those same details and distinguishes constructed observations from execution.

This is author inspection only. Fresh unaided and contextual acceptance remain with the parent controller; status stays Illustrated draft until independently accepted. No real coding-agent run or UI capture was required or performed. Structural validation does not establish technical or visual acceptance.

Process review: **No change needed.** Existing stable-ID resolution, reference inspection and original-byte checkpoint procedures cover this work. The known Git push authentication boundary uses connector blob/tree/commit/ref publication without altering bytes; it does not justify a new transfer framework.
