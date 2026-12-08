# Illustration brief · 01.07

Work order: [#72](https://github.com/databiker/the-way-we-build/issues/72), parent [#196](https://github.com/databiker/the-way-we-build/issues/196). Canonical guide: `01-giving-the-model-tools/README.md`. Candidate remains an Illustrated draft pending independent review.

## Reader and answer

The reader knows that a model generates responses using supplied context, and that retrieval can bring information into that context. No programming, analytics or Fabric knowledge is assumed. The new question is: **How can a model read a file or do something outside its response?**

A tool exposes a capability. The model requests it; runtime software applies permission rules and coordinates execution; the tool acts on the environment and returns output through the runtime to the model as context. A request, action and result are distinct. Available tools and permitted access constrain what can happen. Ordinary approval to run an action and a separate request for more access are distinct decisions; an explicit access grant can change the limits where settings and policy permit it. The evidence, including the current sandboxing source and its scope, is recorded in the sibling research note. This wording correction does not change the pictured permitted read or its labels; preserve the original artwork and historical generation prompt.

## Visible explanation

One constructed, successful file read: the learner asks when the meeting is and asks for `meeting.txt` to be read. Three illustrated stations show Model → Runtime → File-reading tool, with a returned result flowing back through Runtime to Model. The file contains `Tuesday, 10:00`. The model can then answer from that returned evidence. The word Runtime means coordinating software, not a second model or a person. These are responsibilities, not physical machines or deployment boundaries.

Keep exact labels short and readable: `Model`, `Requests a read`, `Read meeting.txt`, `Runtime`, `Checks permission`, `Runs the tool`, `File-reading tool`, `Reads the file`, `meeting.txt`, `Tuesday, 10:00`, `Result returns as context`, `Answer: Tuesday, 10:00`. Identify the trace as `Example: a permitted file read`. Takeaway: `The model requests. The runtime coordinates. The tool acts.`

The file-reading tool is one example. Supporting Markdown introduces search, edit and test capabilities and separates tool evidence from a completion claim. Tool-call syntax/schema, discovery, detailed result interpretation, repeated repair loops and autonomy wait for the following guides. No screenshot is needed: this teaches the relationship, not a product control. No hands-on exercise or observed Copilot run is claimed.

## Art direction and production

Generate one complete landscape storybook page with the actual approved originals as image references. Master: `design/references/reasoning-effort-slide.webp`; technical composition: `design/references/parquet-slide.png`. Also inspected the scenic oracle `design/references/data-lake-slide.webp`. All oracle revisions: `3976dc261979d320a66e569eddbff72b856e1c18`.

Preserve the master oracle's warm restrained parchment, serif title, ink-blue copy, worn panel edges, upper-right owl/shelf/lantern/books, upper-left ivy, lower-left desk and distant lower-right landscape, and bottom takeaway scroll. Central stations and connectors must have the same hand-painted ink-and-watercolor treatment, with generous open space. Use a literal illustrated mechanism, not a generated UI or screenshot. The model can be an illustrated blue brain motif; runtime a small coordination mechanism/checklist; tool an illustrated open paper file. These visual symbols identify software roles; they do not describe anatomy or hardware.

Production route: built-in image generation with original master and technical oracle references. Preserve the original generated PNG unchanged beside the guide. A flattened publication illustration is acceptable; no editable layers claimed. Exact prompt and original-byte checkpoint follow after generation.

## Original-byte checkpoint

- Original generation output: `/workspace/scratch/e0cbb239f483/generated_images/exec-43c8e34e-884e-40f2-a755-9fa7b81f9af6.png`.
- Source: PNG, 1672 × 941, 2,519,477 bytes. The original is accessible locally and retained in place.
- Expected Git blob: `7b6800674af4e5573c2c6752144638e60f7754be`.
- SHA-256: `5e90f4cfd039d31b4e431c12cbfe74f0c7a89694c7fa3fdec5f99b164fe1b94d`.
- Publication path: `book/01-the-worker/03-tools-and-agent-loop/01-giving-the-model-tools/01.07-giving-the-model-tools.png`, branch `work-order-72-giving-the-model-tools`.
- Pre-staging checkpoint: [issue comment](https://github.com/databiker/the-way-we-build/issues/72#issuecomment-7527170095). Direct byte copy; no Drive bridge, resize, crop, export or re-encoding. Local copied-file Git blob matches the original.
- Production used the original master and Parquet images as references. All three original oracles were opened before composing. The actual generated page was inspected: title, request, three responsibility labels, permission and execution copy, file content, return direction, answer and takeaway match the brief. The return crosses the runtime's column, with a result slip under it. Independent review must decide the clarity and visual identity of this exact candidate.

## Generation prompt

The exact submitted prompt is retained in [prompt.txt](prompt.txt). No subsequent image edit was made. Supporting Markdown remains editable; the flattened illustration has no separately editable text or layers.
