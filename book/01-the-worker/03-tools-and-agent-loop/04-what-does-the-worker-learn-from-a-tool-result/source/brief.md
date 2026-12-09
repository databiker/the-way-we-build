# Illustration brief · 01.28

The reader knows that the model requests a named tool with inputs, and the runtime checks permission and runs it. They can now distinguish a returned observation, an error and missing output, and decide which conclusion each supports. The result is new context for the next model step; a successful operation alone does not prove the user's goal.

Use a small word-count example rather than adding domain prerequisites. The desired outcome is a note of at most 30 words. A successful tool result reports 42 words, so the operation succeeded while the note is still too long. A missing file error and absent count both leave the count unknown, for different reasons. Three columns are alternative returns for one request, not successive steps. Full planning, recovery loops and stopping policy wait for following guides.

## Production and references

Generate a complete flattened storybook page with the built-in image tool. Actual references at oracle revision `3976dc261979d320a66e569eddbff72b856e1c18`: `design/references/reasoning-effort-slide.webp` (master identity), `design/references/parquet-slide.png` (technical comparison). Also inspect `design/references/data-lake-slide.webp` for the complete approved oracle set. This page uses the comparison form rather than a scenic metaphor. The paper objects are illustrated explanations, not product screenshots.

## Exact generation prompt

Use case: scientific-educational. Create one complete landscape illustrated guide page matching the provided ORIGINAL references. Image 1 reasoning-effort-slide.webp is the master for visual identity; Image 2 parquet-slide.png guides readable technical comparison. These are references, not edit targets. Warm restrained parchment, dark serif headings, ink-blue copy, softly worn paper, hand-painted watercolor and fine ink throughout the CENTRAL teaching objects. Keep ivy at edges, owl with lantern and books upper right, desk lower left, distant landscape lower right and a takeaway scroll at bottom. Preserve generous open space and reading-size legibility. No screenshots, UI panels or modern flat infographic styling.

Title, upper left across two lines if needed: "What does the worker learn" / "from a tool result?"
Small guide label: "01.28 · Tools and the agent loop"
Subtitle: "The runtime returns tool output as context for the model's next step."
Task ribbon above the teaching area: "Task: note.txt must be at most 30 words"
Request label: "Request: count words in note.txt"

Three generously spaced paper panels compare ALTERNATIVE returns for that same request. Label the group "Three possible returns". Each panel has a substantial storybook illustrated object carrying its result and a downward ink-blue arrow to a separate conclusion slip. Make the measurement visibly different from the error and absent information.

LEFT heading "Measured". Illustrate a small mechanical word counter beside a handwritten note, with a prominent returned paper ticket reading exactly "success: true" and "words: 42". Below arrow, conclusion slip heading "Model can conclude", then large "42 > 30" and "Over the limit". The success marker belongs only to operation completion; do not mark task passed.

MIDDLE heading "Error". Illustrate a file drawer with an empty slot labelled "note.txt", and an error slip reading exactly "File not found". Below arrow, conclusion slip heading "Model can conclude", then "Count unknown" and smaller "Check the path". No invented numeric count.

RIGHT heading "Missing output". Illustrate an empty output tray under a small counting mechanism, with a dashed outline for the missing ticket, plainly labelled "No count returned". Below arrow, conclusion slip heading "Model can conclude", then "Count unknown" and smaller "Inspect the result". Do not label this success, zero or empty file.

Bottom scroll text: "Key takeaway" and "Use the returned evidence, not the success flag alone."
All labels exact; no additional microcopy. Panels and teaching objects must feel like painted physical paper, wood and ink as in the originals. No claims that this is an actual product run. No duplicate outputs or connecting arrows between alternatives.

## Evidence boundary

Constructed example, not an executed agent session or supplied word-count implementation. `success` and `words` are teaching labels, not an MCP output contract. The arithmetic comparison is exact. The unknown states do not imply zero words. The prose supplies source/target limits and distinguishes empty output from a documented zero result.

## Original artwork and producer inspection

Built-in output: `/workspace/scratch/e0cbb239f483/generated_images/exec-75c62f08-38c5-4b2a-82a4-ddccc209a4f2.png`. PNG, 1672×941, 2,667,781 bytes. Original SHA256: `dc1b80da34051727503daba228778b0ba45981946badb68d33cc2122af97424d`; Git blob: `06ed9c5870f8155574733a52ae7c9d4834865a1c`. Destination: `01.28-tool-result.png` beside the guide, branch `work-order-75-tool-results`. [Pre-staging checkpoint](https://github.com/databiker/the-way-we-build/issues/75#issuecomment-7528152163). Copied without conversion or re-encoding; no external staging copy needed.

Producer opened the original and checked title, 30-word task, 42-word return, `success: true`, comparison sign, error, unknown states and arrow directions against the brief. The three alternative returns and supported conclusions can be read directly from the picture. Painted mechanisms, drawer and paper objects carry the explanation in the central area; oracle surroundings, serif hierarchy and takeaway scroll are retained. The decorative counter wheels in the missing-output panel are not measurements: no returned ticket exists. This is a flattened image, not an editable slide. Independent visual and contextual review remain pending.
