# Illustration brief · 01.29

Work order: [#77](https://github.com/databiker/the-way-we-build/issues/77), parent [#196](https://github.com/databiker/the-way-we-build/issues/196). Canonical guide resolved with `python3 scripts/book.py --guide 01.29`. Branch: `work-order-77-agent-planning`; base `eb3ad9838eaa826191beb40d776e67bd6564951b`.

## Reader and answer

The reader knows that an agent combines a model, runtime and tools, and that returned observations inform its next choice. No programming, analytics or Fabric knowledge is needed.

An agent makes a provisional plan by relating the requested outcome and constraints to the information and tools currently available. It proposes manageable actions, including discovering missing information and checking the result. Tool observations can expose an assumption or a more precise target, so the model revises the remaining steps. A written plan is a proposal; calls, resulting files and checks supply execution evidence. A task does not require a formal plan document or a particular planning algorithm.

Learner outcome: distinguish what is proposed, what was observed and what changed in the plan; identify the evidence needed before reporting completion. Stopping budgets, autonomy, complex workflow graphs and multi-agent orchestration wait for later guides.

## Teaching sequence

Constructed example, not an executed agent session. User request: move the meeting to Wednesday in `meeting.txt`; keep its time and the reply deadline unchanged.

1. Proposed plan: read the file, update the meeting day, read back. Its later steps remain provisional.
2. Read observation: `Meeting: Tuesday, 10:00` and `Reply by: Tuesday, 09:00`. Seeing two Tuesday entries makes the exact edit target important.
3. Revised remaining plan: edit only the meeting line; preserve the reply-deadline line; verify both lines. No change has occurred merely because the plan is written.
4. Tools edit and read back. Constructed final observation: `Meeting: Wednesday, 10:00` and `Reply by: Tuesday, 09:00`. It supports this bounded text change, not an update to any calendar or sent invitation.

## Artwork and rebuild inputs

Production route: built-in image generation, complete flattened storybook page. Actual reference files opened before composing: master `design/references/reasoning-effort-slide.webp`, technical `design/references/parquet-slide.png`, scenic `design/references/data-lake-slide.webp`; all pinned at `3976dc261979d320a66e569eddbff72b856e1c18` and unchanged at the branch base. Generation uses master and technical reference images. Master blob `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`; technical blob `a512c26c7518fee1c7e415d1de3057bd8b8a3268`; scenic blob `00731137b50f0be68e1a4383d9bcbe93923b9c49`.

Composition: four numbered paper panels, arranged two by two, read left to right across each row. Physical teaching objects (pencil plan, open file sheet, revised slip and checked readback) drawn with the same ink and watercolor treatment as the originals. Connect observation to revision. Clear distinction between plan cards and returned file text. No product interface or screenshot needed for this concept.

Exact generation prompt is retained in `prompt.txt`. Canonical text remains editable in Markdown; the illustration has no claimed editable layers. Reference images remain in their shared location.

## Original-byte checkpoint

Recorded before staging in [work-order comment](https://github.com/databiker/the-way-we-build/issues/77#issuecomment-7529065349).

- Source: `/workspace/scratch/e0cbb239f483/generated_images/exec-2591388c-9c97-4804-87af-4bdb01e3068a.png`.
- Original PNG, 1672×941, 2,542,075 bytes.
- Expected Git blob: `4111149bc4380651d3569d77e0bc9430a1d64c9f`.
- SHA256: `8149f63ef3ea584cffe20ee7cd8ca883ccb62104826a7b820bdc83abb27e5818`.
- Destination: `book/01-the-worker/03-tools-and-agent-loop/06-how-does-an-agent-make-a-plan/01.29-agent-planning.png`.
- Branch: `work-order-77-agent-planning`.
- Transfer: direct byte-for-byte local copy; no re-encoding, resizing or Drive staging. GitHub binary blob publication and exact-commit verification remain separate handoff checks.
