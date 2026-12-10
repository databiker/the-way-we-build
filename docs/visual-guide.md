# Illustrating The Way We Build

## Canonical oracle set

Open the three originals in the [design language](../design/README.md#draw-the-page) before composing a guide. Use the reasoning-effort original for identity and supply it with the relevant technical or scenic reference when generating a new illustration. Compare the result with the original images at reading size. Change the reference set only with the author’s explicit approval.

Create freely within our established world. Before generation, use the [visual vocabulary](../design/README.md#choose-the-artwork) to discover the existing characters, objects and places that express the lesson's concepts. Supply the actual relevant asset images to the producer alongside the canonical style references, and communicate their meanings. The approved character or object may be redrawn in a new pose, perspective or scene; it need not be pasted unchanged in a whole-page illustration. Preserve its recognizable identity and meaning, not its original composition. Discover selectively rather than attaching the entire library or requiring every object to appear. Invent new artwork for ideas the world does not yet represent.

Use the guide’s research for technical evidence. Preserve the meaning of a recurring object as carefully as its appearance. Ask what the picture might lead someone to believe that the evidence does not support.

## Production routes

Treat each page as three cooperating layers:

| Layer | What is controlled |
| --- | --- |
| Visual identity | Approved palette, typography, character identity and recurring surroundings; reuse approved assets unchanged when assembling them. |
| Composition | The arrangement, hierarchy, scale and relationships that make the answer visible. Choose for the question, not for a rigid template. |
| Teaching artwork | Original concept-specific illustration, in the same watercolor/ink visual language. |

Choose the route that serves the reader, not a required production sequence. Start with whole-page generation when a cohesive explanation is possible; choose assembly when there is a real reason to control particular assets, labels or geometry:

| Route | When it helps | How to produce it |
| --- | --- | --- |
| Whole-page illustration | An integrated page or scenic arrangement where the complete image is the clearest way to tell the story. | Generate against the actual approved originals; review recurring character and identity as well as the central scene. |
| Hybrid illustration | A connected scene or relationship diagram that benefits from preserving the approved recurring assets exactly. | Generate the central scene as one original teaching layer using the actual references. Compose it with approved surroundings and editable text or connectors as useful. |
| Precise editable assembly | Exact labels, diagrams, scale, or layout need controlled geometry or editability. | Use the [template and shared assets](../design/) with editable labels and geometry. |

Composition, density, copy and layout are creative teaching decisions. Use the design language for visual identity and recurring meanings; do not require a scene, template, takeaway scroll, fixed number of panels or verbatim labels for every concept unless an approved identity standard or the work itself calls for them. A detailed technical plate can be just as approachable as an airy storybook scene. Let the question and evidence decide. [Figma elements](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=34-1726) and [layout examples](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=26-1749) are optional.

Keep the canonical text in Markdown. Preserve original image bytes and distinguish a finished painting from a layered composition. If an editable deliverable is needed, keep text, art and meaningful connectors separate and verify the actual file.

For a hybrid scene, choose the teaching area's dimensions and intended composition first. Generate a cohesive illustration sized for that area, with transparent or intentionally integrated edges, rather than cutting independent pictures from a flattened page. Keep necessary relationships inside the scene; use editable labels or connectors when they improve accuracy or readability. The surrounding assets are reusable constraints, not substitutes for a composition. If the default layout does not fit, adapt placement using approved variants or choose the whole-page route rather than fragmenting the artwork to fit a grid.

Record the chosen route, actual reference images supplied to generation (canonical style and relevant visual vocabulary) and their revisions in the existing brief or handoff. Opening a reference in a reviewing session is not proof the generation step received it. If the generation surface cannot accept the required actual references, report that limitation and do not claim the route has been validated. Use an image-capable route that can accept those inputs or leave production blocked.

## Product captures

Keep the main teaching visual illustrated in the original storybook style. Use genuine product screenshots below that illustration as supporting material when the reader needs to recognize the interface. Capture the worked example from a demo workspace where available. An official documentation screenshot can teach a specific control or relationship in another example. Identify that difference in the caption and ask only what the screenshot can answer.

Place supporting captures below the main illustration, beside the relevant guide text. Give it descriptive alt text, credit the source, and record the source revision or capture date and reproduction details in the existing brief. During review, open it at reading size and answer the reader’s question from the visible controls, connections or state. If an exact capture is missing, record that gap in the handoff. Generated interface artwork cannot establish what the product displays.

## Production and visual acceptance

Produce a complete illustrated page using the selected [production route](#production-routes). This applies to procedural guides as well as concept guides: explain the sequence through illustrated teaching objects and relationships. Preserve the storybook treatment throughout the teaching area; parchment, an owl and a scroll around screenshots do not meet this requirement. Keep genuine screenshots as supporting material below the main illustration. Exact copy and geometry are useful when the answer depends on them; they are not prerequisites for a rich concept illustration.

At GitHub reading size, inspect the picture before reading the guide prose. Answer the guide’s question and point to the visual evidence. Look at the teaching area on its own: compare its illustration quality, hierarchy and legibility with the approved originals. Verify every rendered label, connection and number against the evidence. Assess identity and composition separately. Compare each recurring teaching object in the candidate against its relevant approved vocabulary image: would a returning reader recognize the same object or character and infer the same meaning? A strong new composition is welcome; a material identity or meaning drift is a finding to repair. Exact reuse of the owl, background and scroll (where promised) is evidence of identity consistency, not evidence of good illustration. Reject disconnected crops, repetitive cards or mechanical assembly when they obscure a relationship that should be visible in one connected scene. A precise panel comparison or diagram is appropriate when it serves the question. Revise the affected layer if the reader needs the prose to see the central relationship, the styling lives only at the edges, or the rendered facts are wrong.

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

Open the board in an image-capable session and inspect the originals and candidate at reading size. Open the relevant vocabulary assets at the approved revision alongside the board when they are not included; the canonical oracles alone do not establish object-level consistency. The board identifies commit and blob SHAs. For animated artwork, inspect the motion in the browser; a static capture is not sufficient. Use Playwright to capture the comparison or inspect actual rendered pages, not to score similarity between different concepts. Use pixel regression only against an approved baseline for the same stable layout. Keep temporary boards and captures out of Git; share them privately with the reviewer when needed. If the reviewer cannot see the images, visual acceptance remains unresolved. The reviewer must judge visual identity, teaching clarity and readability against the original oracles; structural checks and successful screenshots are evidence, not acceptance.

## One guide on paper and on screen

| Format | What the learner needs | Example from guide 01.03 |
| --- | --- | --- |
| Book page | Enough explanation to understand the idea and try it independently. Reflow the story for a portrait page. | A straightforward latch question leads into a sticking-door problem. The scene explains the value and limits of more thought, then asks what observation could supply the missing information. [Portrait pilot](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=40-1791) |
| Live slide | A figure or question everyone can read while the facilitator speaks. Put the discussion cue and demonstration steps in presenter notes. | Three illustrated cards let the room compare naming the latch’s purpose, explaining its movement and diagnosing why it sticks. [Widescreen pilot](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH?node-id=40-1759) |

Render the actual PowerPoint or PDF beside its reference. Read the slide at presentation size and the page at print size. Check the last line of each card, the gap between words and illustrations, and both rolled ends of the takeaway scroll. A clean Figma frame alone cannot show how a PowerPoint font will wrap.
