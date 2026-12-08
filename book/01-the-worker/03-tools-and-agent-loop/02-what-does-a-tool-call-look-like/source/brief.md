# Illustration brief · Guide 01.26

## Assignment and scope

Issue #73 under parent #196. Stable ID resolved with `python3 scripts/book.py --guide 01.26`; canonical folder is this guide. Base: `3976dc261979d320a66e569eddbff72b856e1c18`. Branch: `work-order-73-tool-call`. Historical issue link is superseded by the indexed folder, not a request to recreate the old flat file.

Develop the outlined trace: named operation, structured inputs and returned result; distinguish model request from runtime execution. The Worker requires no data, analytics or Fabric knowledge. Prerequisite read only: guide 01.07 from accepted PR #200, candidate `f9c4ea08426626a4a8b070fe64b08bd1717f365f`. Continue its `meeting.txt` example because zooming into the same request teaches this question without new scenario knowledge. Do not bring its changes onto this branch.

## One brief

- Known: a model can request a tool; coordinating runtime software checks and invokes it; a result can inform the answer. The guide restates these actors so it can be consulted alone.
- New outcome: read a call's operation name, input labels and values, and matching result; predict what changing a path changes.
- Plain answer: a tool call is a machine-readable request naming an available operation and supplying its required inputs. The runtime handles that request and returns output associated with that call. The request is distinct from the execution and result.
- Picture: magnify a request slip, show a runtime using it to run a file-reading tool, then show the matching result returned to the model. Highlight identical `c1` on the two slips. This is a simplified teaching trace, not any product's complete API message or UI.
- Wait: tool discovery, detailed schema authoring, interpreting untrusted output, repeated agent loops, retries and autonomous planning have neighboring guides.

## Source and production route

Read `research.md` before selecting the illustration. Generate one complete storybook page with the built-in image generation tool using actual original reference files. Preserve the flattened original without re-encoding. Canonical copy stays editable in Markdown; no claim of editable image layers. No screenshot needed because this lesson teaches message anatomy rather than a product control.

All three original oracles opened and inspected at base `3976dc261979d320a66e569eddbff72b856e1c18`:

| Oracle | Blob | Use |
| --- | --- | --- |
| `design/references/reasoning-effort-slide.webp` | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` | Required master: parchment, serif hierarchy, ink-blue copy, owl, edges, scroll |
| `design/references/parquet-slide.png` | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` | Generation reference: technical teaching area, meaningful illustrated objects and labels |
| `design/references/data-lake-slide.webp` | `00731137b50f0be68e1a4383d9bcbe93923b9c49` | Inspected for consistent scenic treatment; no scene needed centrally |

Exact generation request is in `prompt.txt`. Transfer checkpoint, inspection findings and actual checks will be recorded below and in the PR handoff. Independent acceptance belongs to the controller's fresh reviewer; status stays Illustrated draft until that disposition.

## Original-byte checkpoint (before staging)

Recorded to the controller work-order handoff before copying/staging:

- Original: `/workspace/scratch/e0cbb239f483/generated_images/exec-3574b9bc-d824-496b-a4ab-726027031412.png` (built-in image generation output; left intact).
- Destination: `book/01-the-worker/03-tools-and-agent-loop/02-what-does-a-tool-call-look-like/01.26-tool-call.png`.
- Branch: `work-order-73-tool-call`.
- PNG, 2,552,531 bytes; expected Git blob `3d6815ee378fcbf739b2348173b6f0807ff9af77`; SHA-256 `10db96288a6aae33eb41e0ad86f24846e83b8d222ff10eb86c0b7b71f577b173`.
- Exact file copied locally without conversion. Original, publication copy and neutral review copy were compared byte-for-byte equal. No Drive staging needed.
- Neutral review copy: `/workspace/scratch/e0cbb239f483/review-73/candidate.png`.

## Author inspection

Opened all original oracles before generating. Inspected generated page directly: title, operation `read_file`, `arguments`, `path: meeting.txt`, both `call_id: c1` tags, `Tuesday, 10:00`, sequential arrows, runtime permission check/invocation and result-to-model heading are correct. The middle mechanism is explicitly described as software in the prose. The image marks the trace as simplified, with varying field names. Parchment slips and painted file reader keep the technical teaching area in the storybook language; the owl, ivy, desk, distant landscape and scroll retain the original surroundings. No screenshot or editable-layer claim. Integrated prose reads the same three panels and supplies format limits plus the failed-read boundary. A reading-size inspection is recorded separately after rendering the asset for review.

## Actual checks

- `python scripts/book.py --check`: passed (4 parts, 33 topics, 311 unique guides; reading order, folders, notes, relative links).
- `git diff --check`: passed.
- Pillow format verification: valid PNG, 1672 × 941 pixels. This checks image encoding, not editorial quality.
- Original/publication/neutral byte equality: passed against the pre-staging hashes above.
- No live API or learner exercise run. The reading question has an expected reasoning answer only.
- Local browser rendering was not run: Chromium is unavailable in this environment. Controller handles exact-revision comparison and rendered reading-size inspection separately; independent acceptance remains pending.

## Process review

No change needed. The existing procedures cover the work. The unavailable local browser and Git push authentication are execution constraints handled by controller rendering and connector publication; they do not justify another repository framework or weakening visual acceptance.
