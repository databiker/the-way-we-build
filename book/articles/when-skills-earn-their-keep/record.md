# Production record

**Original reader question:** “Write an illustrated article for The Way We Build that explains the research and what it means for industrializing AI.”

**Intent:** Explain the findings and why they matter for dependable, economical execution. Preserve the distinction between evidence, its limits, and the proposed industrial experiment. This is a standalone article, not the sixth chapter; the existing shared reader and chapter order are unchanged.

## Evidence and editorial decisions

Primary source: [Thangarajah, Chen and Hassan, arXiv:2612.26833v1](https://arxiv.org/html/2612.26833v1) (16 December 2026). Reviewed Sections II, III, IV, V, VI, VII and IX. Read the original paper and its current linked Superpowers skills; did not run an external deep-research service or conduct the proposed ablation study.

- Section II: 500 tasks; 76.4%, 78.6%, 79.0%, 89.2% resolved, and 10.5, 22, 27, 26 median calls. Motivating study separate from the factorial study.
- Sections IV–VI: 54 comparisons, 9 significant gains, 0 significant declines, median 20% individual outcome change; 8/11 vs 1/43 at the exploratory 30% diagnostic criterion. Scope uses a proxy for breadth and benchmark is a confound. Input-volume ratios estimated, not actual token bills.
- Section VII: on Pro, SP-Fix +11.3 percentage points against original SP (60 rescued, 28 broken) and +9.2 points against no library, with 124 vs 65 vs 39 median calls (modified, original, none). On Verified, +0.2 points over SP, not significant. Extra effort and wider scope not isolated by the experiment.
- Section IX: one execution per task/setting, differing library-use prompts, proxies, limited benchmark/model/harness coverage. The industrial workflow and four-arm ablation comparison are proposals, not findings.

## Art

Original references actually inspected and supplied to the illustrator (base commit `445176c846a4fa36fff8f61b946cbb21492d20d3`):

- [Worker](../../../design/characters/robot.png), Git blob `0a70246394227266704ba6df2ff80f22487e103b`.
- [Chapter 5 workshop scene](../../chapters/05-change-one-thing/scenes/06-workshop.png), Git blob `e015027150856e3bd2a1b1128e460364dddf8174`.

Image brief: show the Worker comparing instructions for a brass fitting with a purpose-built inspection gauge for the same fitting. Preserve cream enamel, blue and brass details, gold flower, leather apron, green bench and timber workshop. No baked-in text. Generated new PNG (original: `generated_images/exec-eae6a3f3-8e50-4549-93cb-25eef5cd47d6.png`), 3,288,047 bytes, Git blob `a9b84a7557701567d82991927d036bf571bf8b29`. Copied original bytes exactly.

Original evidence diagrams have editable SVG sources with PNG exports at 1600px width. Each shows a distinct comparison or mechanism; the process diagram is explicitly proposed practice, not empirical evidence. Inspected all four at intrinsic size and at 390px: figures do not clip; small labels require zoom on a phone, so pivotal values remain in text/alt text. An attempted local HTML preview failed because Chromium's executable was not installed. No live shared-reader phone/desktop test was run.

## Independent reviews

Separate fresh model sessions, not human comprehension tests. Candidate text was revised in response to the source, editorial and reader checks; visual check examined the final PNGs. A follow-up editorial check accepted the revised article. See [review evidence](reviews/independent-checks.md).

**Draft decision:** Suitable for reader review as an illustrated standalone article. Not accepted for live publication; no merge or deployment authorized. A shared reader integration is a separate change.

## Reviewed file receipts

- `README.md` SHA-256 `2b304dbd794cb67dc0fa0836756ff8ae5d04132d65c2bad569dbcd6aac7c473c`
- `figures/from-discovery-to-production.png` SHA-256 `02c7d1d7becbe39816a92adb8abea2feec1546a4c30e561b233dfd21924c6420`
- `figures/from-discovery-to-production.svg` SHA-256 `a7f83b7c87977007cd8488b945d7ec3c9cf7cae45c66bcef5e7d64e6b6970e5d`
- `figures/manual-and-gauge.png` SHA-256 `74b92133f809fc06f2866053937992254d4bccb0c3430f343c73d7652eca356c`
- `figures/more-work.png` SHA-256 `787f25a7763713197aaca483f5a699c6ad600097729fda22fc1b7ee234d63670`
- `figures/more-work.svg` SHA-256 `00485b5f0f4e76275738bb4fab5f588214e9d60eb64b3b0afa89cac36c0546b5`
- `figures/verification-tradeoff.png` SHA-256 `39d8a4d95f8aa948cfdfa25632b680e4c5ac23eb2b935236679f69a010cf4ce7`
- `figures/verification-tradeoff.svg` SHA-256 `12d367f718ff2e2c8c1adabd45d3ec68c7f9e656b8ca078e26d8f2b80058df6c`
- `figures/what-the-test-proves.png` SHA-256 `ac3e4835cf3ffd9a46575312abcbfd4521aafaadf45638cbe2de43a5ee175d4f`
- `figures/what-the-test-proves.svg` SHA-256 `20561296891b899f20047ce1290eb6f6d7c927f9ca3a8fb204a8af37f9f532e1`
