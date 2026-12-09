# Illustrating The Way We Build

## Canonical oracle set

Use the author's three approved original images as the fixed visual references for the collection. Open and inspect the actual images before composing a new guide.

| Oracle | What it governs |
| --- | --- |
| [Giving the Model Time to Think](../design/references/reasoning-effort-slide.webp) | **Master visual identity.** The original storybook aesthetic, restrained warm parchment, dark serif titles, ink-blue copy, character treatment, open space, panel framing, edge decoration and takeaway scroll. |
| [What Is a Parquet File?](../design/references/parquet-slide.png) | **Technical explanation and comparison.** A clean central teaching diagram, compact supporting explanation, readable labels and restrained information density. |
| [What Is a Data Lake?](../design/references/data-lake-slide.webp) | **Scenic metaphor.** A dominant scene that makes an abstract concept intuitive, with supporting panels and a memorable takeaway. |

Always use the reasoning-effort oracle for visual identity; choose the Parquet or Data Lake reference for the teaching composition as appropriate. Keep teaching characters optional and scenery subordinate to the explanation. The recurring owl and recognizable storybook surroundings are part of the collection's visual identity; their exact pose, placement and arrangement are not fixed. The aesthetic does not require a metaphor; a literal technical diagram is equally at home. Match the visual language and clarity, not a rigid layout. Review the actual rendered guide against these originals, never against a chain of recent generated drafts. Change the oracle set only with the author's explicit approval.

These are visual acceptance references, not independent technical evidence. Check each guide's claims against authoritative sources and ensure the illustration conveys the correct relationships. An attractive image that misrepresents a concept is not a pass.

The [workshop and factory diagram](../design/references/workshop-and-factory.webp) remains a useful supplementary example for roles, boundaries and flows; it is not an additional oracle.

## Reusable GitHub assets

The [storybook kit](../design/storybook/README.md) stores the reusable background, transparent default owl/shelf and takeaway scroll, SVG layout/panel definitions and bundled fonts. Assemble the fixed surroundings with guide-specific editable copy and teaching artwork using `scripts/assemble_guide.py`. Guide 01.13 is the first assembly proof. For kit-based assembly, reuse the stored surroundings unchanged; introduce owl poses or layout changes as reviewed shared variants. The kit is derived from the approved originals and does not replace their role as acceptance references. Figma is an optional editor for these assets.

## The shared visual language

When an object carries a concept across guides, preserve its meaning as carefully as its appearance. Compare the central object with the owl at reading size. Look for the same quality of ink, texture, light and detail. Check whether a reader can tell what changed and what stayed the same. The [visual vocabulary pilot](../design/storybook/vocabulary/) demonstrates both independently painted objects and a connected scene. Keep precise measurements and changing facts in editable labels or diagrams.

- Use the softly worn paper edges in the originals when drawing paper panels or pieces. Give each pictured object a teaching purpose. A reader should be able to follow the picture using familiar words and the new term the guide explains.
- Use warm parchment, dark serif titles and ink-blue explanatory text. Keep the recognizable owl and restrained edge scenery, but vary their arrangement when it improves the composition. Keep decorations out of the teaching area. Avoid expanding decorative scenery into the teaching area unless the scene itself explains the concept.
- Use characters and familiar objects only when they clarify the actual concept. Keep the canonical guide copy editable in Markdown. An original flattened illustration is acceptable for the illustrated-guide collection when its actual appearance and content meet these standards; do not claim it has editable layers. Preserve original bytes. If the requested deliverable is an editable composition or slide, keep text, artwork and meaningful connectors separately editable and verify the actual format. [Reusable Figma elements](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=34-1726)
- Choose the arrangement that best answers the learner’s question. The six layout guides include a model comparison, a pipeline process and a shortcut work order. Their dashed boxes mark where guide-specific illustrations go. [Figma layout guides](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=26-1749)

## Variation within the visual language

Think of each guide as a page in the same illustrated book, not a slide duplicated from a template. Preserve the original oracles, palette, typography, paper texture, character identity and watercolor/ink treatment. Do not introduce a new aesthetic to create variety.

- Select a layout based on the explanation: dominant scene, side-by-side comparison, sequence, annotated object, or relationship diagram. These are starting points, not mandatory templates.
- Give the owl a small repertoire of recognizable static poses: alert, curious, sleepy, excited and playful. Vary gaze and placement to support the page without distracting from its subject. Preserve its proportions, coloring and drawing style.
- Reuse reviewed props, paper panels, arrows and connectors when they help. Create new teaching objects when the concept requires them; do not force a generic prop or character into every explanation.
- Treat the current background as a default, not a requirement. Correct the awkward pen in a new reviewed background revision; preserve the original asset until the replacement is accepted.
- Review variety across neighboring pages as well as the individual image. Repetition is acceptable when it aids comprehension, but avoid mechanically repeating composition or decorative poses.

Register reusable variants in the storybook kit only after visual review against the original oracles. An unapproved asset is a candidate, not a production default. Do not require editable assembly for whole-page illustration.

## Production routes

Treat each page as three cooperating layers:

| Layer | What is controlled |
| --- | --- |
| Visual identity | Approved palette, typography, character identity and recurring surroundings; reuse approved assets unchanged when assembling them. |
| Composition | The arrangement, hierarchy, scale and relationships that make the answer visible. Choose for the question, not for a rigid template. |
| Teaching artwork | Original concept-specific illustration, in the same watercolor/ink visual language. |

Choose the route that serves the reader:

| Route | When it helps | How to produce it |
| --- | --- | --- |
| Whole-page illustration | An integrated page or scenic arrangement where the complete image is the clearest way to tell the story. | Generate against the actual approved originals; review recurring character and identity as well as the central scene. |
| Hybrid illustration | A connected scene or relationship diagram that benefits from preserving the approved recurring assets exactly. Prefer this route when identity drift is a known risk and the concept can be composed around those assets. | Generate the central scene as one original teaching layer using the actual references. Compose it with approved surroundings and editable text or connectors as useful. |
| Precise editable assembly | Exact labels, diagrams, scale, or layout need controlled geometry or editability. | Use the kit and editable diagram primitives; integrate illustrated artwork where it helps explain the concept. |

Composition patterns are examples, not requirements for equal cards or fixed placements. A dominant scene can follow the [Data Lake original](../design/references/data-lake-slide.webp); a comparison can follow the [reasoning-effort original](../design/references/reasoning-effort-slide.webp) or [Parquet original](../design/references/parquet-slide.png); the [workshop and factory example](../design/references/workshop-and-factory.webp) illustrates relationships and flow. The [layout production proofs](https://github.com/databiker/the-way-we-build/issues/220) are planned examples until accepted. A sequence should show the change between steps; an annotated object should place labels near the parts they explain. A relationship scene should make its connections, roles and dependencies visible in the artwork itself.

For a hybrid scene, choose the teaching area's dimensions and intended composition first. Generate a cohesive illustration sized for that area, with transparent or intentionally integrated edges, rather than cutting independent pictures from a flattened page. Keep necessary relationships inside the scene; use editable labels or connectors when they improve accuracy or readability. The surrounding assets are reusable constraints, not substitutes for a composition. If the default layout does not fit, adapt placement using approved variants or choose the whole-page route rather than fragmenting the artwork to fit a grid.

Record the chosen route, actual reference images supplied to generation and their revisions in the existing brief or handoff. Opening a reference in a reviewing session is not proof the generation step received it. If the generation surface cannot accept the required actual references, report that limitation and do not claim the route has been validated. Use an image-capable route that can accept those inputs or leave production blocked.

## Product captures

Keep the main teaching visual illustrated in the original storybook style. Use genuine product screenshots below that illustration as supporting material when the reader needs to recognize the interface. Capture the worked example from a demo workspace where available. An official documentation screenshot can teach a specific control or relationship in another example. Identify that difference in the caption and ask only what the screenshot can answer.

Place supporting captures below the main illustration, beside the relevant guide text. Give it descriptive alt text, credit the source, and record the source revision or capture date and reproduction details in the existing brief. During review, open it at reading size and answer the reader’s question from the visible controls, connections or state. If an exact capture is missing, record that gap in the handoff. Generated interface artwork cannot establish what the product displays.

## Production and visual acceptance

Produce a complete illustrated page using the selected [production route](#production-routes). This applies to procedural guides as well as concept guides: explain the sequence through illustrated teaching objects and relationships. Preserve the storybook treatment throughout the teaching area; parchment, an owl and a scroll around screenshots do not meet this requirement. Keep genuine screenshots as supporting material below the main illustration. The [Silver ledger brief](../book/02-the-work/07-medallion-and-data-products/10-silver-conform-for-reuse/source/brief.md) shows how verified rows, exact copy and a reader question can guide one image.

At GitHub reading size, inspect the picture before reading the guide prose. Answer the guide’s question and point to the visual evidence. Look at the teaching area on its own: compare its illustration quality, hierarchy and legibility with the approved originals. Verify every rendered label, connection and number against the evidence. Assess identity and composition separately. Exact reuse of the owl, background and scroll (where promised) is evidence of identity consistency, not evidence of good illustration. Reject disconnected crops, repetitive cards or mechanical assembly when they obscure a relationship that should be visible in one connected scene. A precise panel comparison or diagram is appropriate when it serves the question. Revise the affected layer if the reader needs the prose to see the central relationship, the styling lives only at the edges, or the rendered facts are wrong.

Before independent visual acceptance, make the candidate and the original oracles available together at exact Git revisions. The comparison helper creates a self-contained local HTML board from the committed image bytes; it does not change the artwork or give a verdict.

```sh
# Set candidate_commit, artwork_path and approved_main_commit for this review.
review_dir=$(mktemp -d)
python3 scripts/visual_review.py --candidate "$candidate_commit" \
  --asset "$artwork_path" --oracles "$approved_main_commit" \
  --out "$review_dir/review.html"
# If a browser capture is needed, with Playwright and Chromium installed:
npx --yes playwright@1.63.0 screenshot --viewport-size="1920,1080" \
  --full-page "file://$review_dir/review.html" "$review_dir/review.png"
```

Open the board in an image-capable session and inspect the originals and candidate at reading size. The board identifies commit and blob SHAs. For animated artwork, inspect the motion in the browser; a static capture is not sufficient. Use Playwright to capture the comparison or inspect actual rendered pages, not to score similarity between different concepts. Use pixel regression only against an approved baseline for the same stable layout. Keep temporary boards and captures out of Git; share them privately with the reviewer when needed. If the reviewer cannot see the images, visual acceptance remains unresolved. The reviewer must judge visual identity, teaching clarity and readability against the original oracles; structural checks and successful screenshots are evidence, not acceptance.

## One guide on paper and on screen

| Format | What the learner needs | Example from guide 01.03 |
| --- | --- | --- |
| Book page | Enough explanation to understand the idea and try it independently. Reflow the story for a portrait page. | A straightforward latch question leads into a sticking-door problem. The scene explains the value and limits of more thought, then asks what observation could supply the missing information. [Portrait pilot](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=40-1791) |
| Live slide | A figure or question everyone can read while the facilitator speaks. Put the discussion cue and demonstration steps in presenter notes. | Three illustrated cards let the room compare naming the latch’s purpose, explaining its movement and diagnosing why it sticks. [Widescreen pilot](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=40-1759) |

Render the actual PowerPoint or PDF beside its reference. Read the slide at presentation size and the page at print size. Check the last line of each card, the gap between words and illustrations, and both rolled ends of the takeaway scroll. A clean Figma frame alone cannot show how a PowerPoint font will wrap.
