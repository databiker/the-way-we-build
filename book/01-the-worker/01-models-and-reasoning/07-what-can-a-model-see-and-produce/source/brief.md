# Illustration brief · 01.19

Work order: https://github.com/databiker/the-way-we-build/issues/57

Selected guide: 01.19, `07-what-can-a-model-see-and-produce/`. Batch #175, claim comment 7504352793. Independent branch from main f9862469ee534e52beb37ae313b5a0da89a48d73; prior 01.16 accepted content read from PR #176's read-only checkout.

The reader knows models generate responses from supplied information and can be wrong. They now need to compare what forms a model can accept with what it can produce, and distinguish that capability from actions supplied by its environment. The answer: model capabilities vary; text (including code), image, audio and video support must be checked separately for input and output. Reading an image does not establish image generation, and producing SQL does not run a query.

The picture makes three illustrative profiles visible: text/code to text/code; text plus an image to text; text plus an optional reference image to a generated image. These are examples of capability combinations, not exhaustive classes or model recommendations. Literal illustrated sheets and paintings, arrows and framed capability labels supply the mechanism. A separate narrow bottom band places SQL output next to an environment-owned tool and locked database, with the tool/access requirement explicit. Audio/video are acknowledged as other separately checked capabilities. The next guide owns quality, speed and cost selection; detailed context, tools and permissions wait.

## Production and reference inputs

Complete page generated with built-in imagegen, using actual master and Parquet originals as reference images. All three original oracles inspected before composition. Warm parchment, hand-painted teaching objects, dark serif title, ink-blue supporting copy, upper-right owl/shelf, edge ivy, lower-left desk, distant lower-right landscape and takeaway scroll. No screenshots or interface captures are needed for this concept.

Oracle revision: f9862469ee534e52beb37ae313b5a0da89a48d73.

- `design/references/reasoning-effort-slide.webp`, blob `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` (identity).
- `design/references/parquet-slide.png`, blob `a512c26c7518fee1c7e415d1de3057bd8b8a3268` (technical comparison).
- `design/references/data-lake-slide.webp`, blob `00731137b50f0be68e1a4383d9bcbe93923b9c49` (inspected scenic oracle).

Exact generation input is preserved in `prompt.md`. Original output bytes will be copied unchanged beside the guide; this is flattened artwork, not editable layers. Technical evidence is in the sibling research note. Self-check and independent acceptance disposition belong in the PR handoff.

## Original-byte checkpoint

Original generated file: `/workspace/scratch/b5a91454620e/generated_images/exec-888f62e3-5c4b-42b4-b4d8-138664292024.png`. PNG, 1672×941, 2,611,862 bytes. Preserved unchanged at `../01.19-model-inputs-and-outputs.png`.

- Expected Git blob: `545828904b7da8d736825e7f3049068440029a3a`.
- SHA-256: `85b242311f9157441c3f9ab3502bed401046ebb72c89ccdf0db2d77eec07fd9b`.
- Pre-staging durable checkpoint: issue #57 comment 7504431963.
- Original, copied bytes and Git hash checked locally. No Drive bridge or cleanup required.
