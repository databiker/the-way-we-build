# Illustration brief · Guide 01.17

Work order: [#60](https://github.com/databiker/the-way-we-build/issues/60). Branch: `work-order-60-break-down-hard-problem`. Approved base: `622d4ec0314e6f4d2c970eddf1714741be9822ae`. Existing work: issue claim 7505817179; no competing production branch used. Guide 01.03 at `2c9f10706aa523f577894e2fbc4ef94f7193359b` was read only as neighboring scope; this branch starts on approved main.

The learner knows that more reasoning can work with available facts but cannot supply absent project rules. They now need to turn one hard question into smaller questions whose answers can be checked and used together. The picture must make expected selection, observed selection, a proposed correction and required final checks visible. Tool execution, multiple workers and a coordinated work graph wait.

**Answer before drawing:** define the desired result, split the investigation into specific subquestions, check each answer against evidence, use earlier answers to resolve dependent questions, then verify the combined result against the original request. Keep simple work direct. Decomposition does not execute repairs or guarantee correctness. See [research](../research.md).

## Composition and exact content

Complete landscape storybook page, using the master for visual identity and Parquet for a literal technical teaching composition. One narrow direct-work comparison; a dominant three-step illustrated report repair. Hand-painted ledger rows, rule card, magnifying glass, filter funnel and test slips give the central teaching area the original illustration quality.

All figures are constructed, supplied observations. Source rows: Ava / West / $20; Ben / East / $30; Mia / West / $40. Rule: West rows only. Observed faulty calculation uses all three rows: $90. Expected West total: $60. Three ordered questions: Which rows belong? Which rows were used? What needs changing? The proposed correction uses the requested region before summing. A separate required-check strip says West → $60 and All regions → $90. Never mark these tests as passed. Include an explicit boundary: “A proposed repair still needs to be run and checked.”

The final prompt is in [prompt.md](prompt.md). No supporting interface capture is needed: this is a conceptual worked example, not a product-recognition task.

## Oracle checkpoint

All three originals were opened and inspected before composition. Revision for all: `622d4ec0314e6f4d2c970eddf1714741be9822ae`.

| Original | Git blob |
| --- | --- |
| `design/references/reasoning-effort-slide.webp` | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` |
| `design/references/parquet-slide.png` | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` |
| `design/references/data-lake-slide.webp` | `00731137b50f0be68e1a4383d9bcbe93923b9c49` |

Production route: built-in image generation, complete flattened page; actual master and Parquet originals supplied as visual references. Markdown remains editable; the generated artwork does not claim editable layers. Preserve original output bytes at the guide top level. Generation provenance and integrity belong in `generation.json`; no assembly recipe is claimed.

## Author inspection

Opened the actual generated original and a temporary 1000-pixel-wide rendering of those unchanged bytes before writing and self-checking the integrated guide. The expected pair, observed three-row ledger and proposed filter make the investigation answer visible. Checked all rendered names, regions, amounts, totals, question labels, arrows, unticked checkboxes and the proposed-versus-executed boundary against the research. At this reading size the central ledger and labels remain legible; the central objects retain the hand-painted ink-and-watercolor treatment of the originals. The canonical Markdown describes the visible objects and final verification without claiming an agent run.

Original: `/workspace/scratch/0cb2750c20fb/generated_images/exec-4083a145-04c7-47df-bae9-911c438b1006.png`; destination: `../01.17-break-down-a-hard-problem.png`; 2,568,661 bytes, 1659 × 948 PNG; expected and copied Git blob `0181d69ecb7a27d3421dbf62897b13df1c433ecf`. Original retained. No bridge or transformation was needed. See `generation.json` for SHA-256 and provenance.

Structural validation: `python3 scripts/book.py --check` passed for 311 unique guides; `git diff --check` passed. A one-off arithmetic/provenance check confirmed West $60, all regions $90, and the original and copied hashes. These checks do not establish independent acceptance. Independent acceptance belongs to the batch controller; this production handoff remains an Illustrated draft.

Tooling limitation: a browser capture could not run because Playwright's browser executable and the system Chromium payload were absent. The actual image was inspected directly and rendered at 1000 pixels with PyMuPDF for reading-size inspection; temporary inspection files are outside Git. No claim of browser/site rendering is made.

Process review: **No change needed.** The work order and repository procedures supplied sufficient guidance. The isolated browser-executable gap was a tooling issue with a bounded existing rendering fallback; it does not justify changing repository instructions. Research, illustration, prose and independent acceptance remain separate checkpoints.
