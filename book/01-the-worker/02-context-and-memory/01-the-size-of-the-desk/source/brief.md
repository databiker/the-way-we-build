# Illustration brief · 01.04

Work order: [#62](https://github.com/databiker/the-way-we-build/issues/62), within [#184](https://github.com/databiker/the-way-we-build/issues/184). Canonical question: **What is a context window?**

## Teaching decision

The reader knows that models process tokens and that more reasoning cannot supply missing project information. They now need to explain a context window as finite capacity for one model request, distinguish its current contents from available project files, and recognize that input and generation need capacity. Detailed message roles, retrieval, budget arithmetic, compaction and durable memory have later guides.

Evidence-based answer: a context window is the token limit on information a model can process in a request. The surrounding software assembles inputs such as instructions, question, selected history and retrieved content. Available files do not all enter the request. Generation also needs room; exact input/output/reasoning accounting depends on model and runtime. Adding context does not change training. See the guide's research note for verified sources.

Make this visible through a finite illustrated desk: available project files sit outside, one chosen excerpt travels via an arrow labelled software assembles input into a bounded working area holding instructions, question, selected history and that excerpt. A visibly empty part is reserved for the response. Token-capacity label crosses the working area. This is an explanatory analogy, not an actual product interface, numeric allocation or literal model memory.

## Production route and references

Generate one complete flattened storybook page with the built-in image tool. Preserve its original bytes; Markdown remains the canonical editable copy. No screenshot or simulated product interface. No separate editable layers promised.

Reference revision: `da2f6f53f9c32930bbee71e66c16063e7d33803d`.

- `design/references/reasoning-effort-slide.webp`: master identity.
- `design/references/parquet-slide.png`: technical comparison clarity.
- `design/references/data-lake-slide.webp`: inspected scenic oracle; main composition uses the first two.

All three originals were opened before composition. Keep restrained parchment, ink-blue text, dark serif title, worn paper objects, owl/books/lantern at top right, ivy edges, small lower-left desk and lower-right landscape, and takeaway scroll. Teach through painted objects in the central area too.

## Generation prompt

Use case: scientific-educational. Create an original complete landscape illustrated field-guide page titled exactly “What Is a Context Window?” Use reference image 1 (reasoning effort) as the master visual identity and reference image 2 (Parquet) for technical teaching clarity. Use the warm parchment, storybook watercolor and fine ink throughout central artwork, dark serif headings and ink-blue explanatory copy. Preserve the recurring owl/books/lantern shelf at top right, edge ivy, tiny lower-left desk, distant lower-right landscape and full bottom takeaway scroll. Keep all labels large and spacious at 1000-pixel reading width.

Subtitle: “The model’s finite working space for one request.” Central scene: a compact illustrated open filing cabinet on the left, outside a large clearly bounded wooden tabletop on the right. Left heading “Available project files”. Cabinet contains several papers; one visible paper says “Churn rule”. Below cabinet: “Stored does not mean included.” One unambiguous arrow from a selected paper toward the tabletop reads “Software assembles input”. The main desk is titled “One model request”. Inside its boundary lie four clearly separated worn paper cards, labelled “Instructions”, “Your question”, “Selected history”, “File excerpt”. The File excerpt card says “Churn rule” and “30 days inactive”. The rightmost portion of the same desk is visibly empty, subtly outlined and labelled “Room for the response”. No arrow enters this empty area. Along the entire desk’s front edge draw one continuous double-ended bracket labelled “Context window · measured in tokens”, encompassing both input cards and response space. Under the main desk a short caption says “Exact limits depend on the model and software.” The cabinet must remain visibly outside that bracket. Main teaching concept: finite per-request capacity, several inputs share it, stored files are separate until included, leave room for generation. No numbers, no capacity percentages, no brain metaphor, no extra arrows, no screenshots, no UI panels, no claims that the model automatically sees all files. Bottom scroll exact takeaway: “Available to retrieve ≠ included in context.” Keep the entire scroll visible. Original painted technical illustration, not stock icons.


## Original-byte checkpoint

Original output: `/workspace/scratch/e0cbb239f483/generated_images/exec-7a3d40b0-0595-4a0c-a44e-8352a28c7d19.png`. Publication asset: `../01.04-context-window.png`, original PNG 1672 × 941 pixels, 2,563,701 bytes. Expected Git blob captured before copying: `87252dffb75fcc490a412390de38d82790c0458f`; original SHA-256 `438833563fef7e2f072bc6cbca54c2fc44c47cf7b60a00136d5fec77ec0f62b2`. Source remains in place. Copied directly without resizing or re-encoding; no transfer staging or cleanup needed. Durable pre-staging checkpoint is on work order #62.

## Author inspection

Opened the original generated picture and a temporary 1000-pixel-wide reading-size preview, then read the integrated Markdown. Verified every rendered label: title, subtitle, project-file cabinet, software-input arrow, four inputs, hypothetical 30-day rule, response area, full token bracket, model/software qualification and takeaway. Cabinet remains outside capacity bracket. The central painted wood and worn-paper objects carry the concept in the same storybook treatment as the original references; surrounding owl, ivy, desk, landscape and scroll remain visible. The arrow denotes software bringing available information into the assembled input; it is not a separate instruction hierarchy or a claim that every input comes from the cabinet. The prose explains the schematic response area and analogy limits. This is author inspection only; independent acceptance remains pending.
