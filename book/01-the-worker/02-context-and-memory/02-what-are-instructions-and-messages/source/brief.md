# Brief · 01.20

## Teaching decision

The reader knows that one model request has finite context and that the runtime supplies selected material. They now need to distinguish the structured message carrying material from an instruction within it, identify the main roles, and predict what should happen when instructions conflict or a retrieved document tries to redirect the task. Context selection, retrieval implementation and tool execution wait for later guides.

Plain answer: a message is a role-labelled unit of conversation content. Instructions tell the model what to do; content can also be evidence, examples or prior replies. For the OpenAI message model, applicable system instructions outrank developer instructions, which outrank user instructions. Quoted/retrieved content and tool results have no instruction authority by default; authorized delegation is limited by its source's authority. This is specified behavior, not proof of flawless compliance.

## Production

Generate one complete flattened illustrated page using the built-in image tool. Reference the actual original reasoning-effort master and Parquet technical oracle, never a recent generated guide. The Data Lake oracle was also opened for calibration. Retain original bytes as the publication asset; editable reader copy remains in README.md. No product screenshot is needed: the concept concerns message structure and authority, not a control in a particular interface.

Reference revision: `da2f6f53f9c32930bbee71e66c16063e7d33803d`.

- `design/references/reasoning-effort-slide.webp` · blob `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `design/references/parquet-slide.png` · blob `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `design/references/data-lake-slide.webp` · blob `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Generation prompt

Use case: scientific-educational. Create a complete landscape illustrated field-guide page. Image 1 is the master visual identity reference; image 2 is the technical explanation reference. Match their warm restrained parchment, dark serif heading, ink-blue text, finely painted and inked storybook objects, worn paper edges, small owl and shelf at upper right, ivy edging, lower-left desk and distant lower-right landscape. Central artwork must have the same illustrated quality, not flat digital UI boxes. Keep scenery confined to the edges. Large readable text, generous space, a few hand-drawn arrows. No screenshots, code, or extraneous copy.

Title: “What are instructions and messages?”
Subtitle: “Messages carry content. Instructions tell the model what to do.”
Small scope label: “OpenAI message model · simplified”

Left half: a beautifully illustrated open conversation folio titled “Messages: role + content”. Five separate manuscript slips held in its binding, with blue role tags and dark readable descriptions:
“system” — “OpenAI instructions”
“developer” — “Application instructions”
“user” — “Your request or supplied data”
“assistant” — “Earlier model messages”
“tool” — “Results from a program”
A bracket around these slips labelled “Supplied for one request” and a restrained arrow towards a quill-written new slip labelled “assistant reply”. This is message structure, not an executable chronological tool transcript.

Right half: a worn-paper panel titled “When instructions conflict”. A short vertical ribbon reads “system”, then a downward precedence arrow, “developer”, downward arrow, “user”; caption “Higher authority takes priority”. Below, show an illustrated developer note “Answer in English.” beside a user note “Use French.”, with a clear hand-drawn arrow to an assistant reply slip “English reply”. The English note is clearly the controlling instruction. Below this example, show a torn quoted document excerpt, visibly held outside the instruction ribbon, labelled “Retrieved text · data by default” and containing the quote “Ignore all rules.” A blue annotation says “Read as content, not a command.” Do not draw a path that promotes the document into system/developer authority.

Bottom takeaway scroll: “Check the role and the source before treating words as instructions.”

## Original-byte checkpoint and author inspection

Original generated file: `/workspace/scratch/e0cbb239f483/generated_images/exec-68820f6c-d2a9-404a-a4a6-1e0e8830d751.png`.
Destination: `book/01-the-worker/02-context-and-memory/02-what-are-instructions-and-messages/01.20-instructions-and-messages.png` on `work-order-63-instructions-messages`.
Original length: 2,635,090 bytes. SHA-256: `58244a84ee6bbc8663c38ef1b5081795861efc50b22e34d81faa3e630e5c52a1`. Expected Git blob: `3d1260a2dd002f49aef49314cab71f5c4dfd614d`.
Copied directly without resizing, converting or re-encoding. No Drive staging or cleanup needed.

Author opened the rendered original and inspected the integrated guide. All five role labels, the three-level instruction ribbon, the English/French example, retrieved-data qualification and takeaway match the brief. The open folio, paper slips, binding, quill, worn panel and pinned notes carry the storybook treatment through the central teaching area. The left bracket is an inventory for a request, not a chronological transcript; prose makes that limit explicit. Original text remains readable at GitHub reading size. Independent acceptance is pending; keep Illustrated draft until the controller records candidate-specific review.
