# Illustration brief · 01.21

## Reader and answer

The reader knows a context window limits one request and that messages have roles. The new idea is assembly: software running the agent combines the current request, applicable instructions, selected history and supplied evidence into each model input. A reachable record remains outside that input until content is included, directly or through a retrieved result. A later tool result can change the next input. Specific packaging and automatic inclusion depend on the runtime and settings.

Use a process diagram illustrated as a storybook workbench, with a concrete hypothetical churn question. Show multiple sources passing through the runtime into one bounded input folio. A lower retrieval route must visibly separate available project records from the file excerpt supplied after a read. A short model-request/tool/result sequence explains why input changes between steps. Avoid teaching retrieval algorithms, token arithmetic, memory and instruction precedence; those have their own guides.

## References and production

Built-in image generation, complete original flattened page, referencing the actual master `design/references/reasoning-effort-slide.webp` and technical-composition oracle `design/references/parquet-slide.png`. All three originals were opened, including scenic `data-lake-slide.webp`. Oracle revision: `da2f6f53f9c32930bbee71e66c16063e7d33803d`.

Oracle blobs: master `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`; technical `a512c26c7518fee1c7e415d1de3057bd8b8a3268`; scenic `00731137b50f0be68e1a4383d9bcbe93923b9c49`.

## Exact teaching copy

Title: How is context assembled?
Subtitle: The runtime prepares the model's input for each step.
Source cards: Instructions / Cite the source. ; Your message / Find our churn rule. ; Selected history / We mean monthly churn.
Runtime station: Runtime / Software running the agent / Select · combine · fit
Input folio: Input for one model request / Instructions / Your message / Selected history / File excerpt: 30 days inactive
Folio arrow destination: Model
Lower cabinet: Available project records / churn.md / archive / sales.csv
Retrieved slip: Read tool → File excerpt
Short sequence: Model requests a file → Runtime runs the tool → Result joins the next input
Takeaway: Available records enter context only when supplied.

The 30-day rule is invented for the teaching example, not an actual business definition or empirical finding. Layout order is illustrative, not a universal message order. No product screenshots required.

## Original-byte checkpoint

Original: `/workspace/scratch/e0cbb239f483/generated_images/exec-b4a9b4b2-1022-4578-af80-deadaf7c1471.png`.
Destination: `book/01-the-worker/02-context-and-memory/03-how-does-context-get-onto-the-desk/01.21-context-assembly.png`.
Branch: `work-order-64-context-assembly`.
PNG, 1672 × 941, 2,620,240 bytes. Original Git blob SHA: `2fc0d53bbbe7a330cc8b0fd3d9c3604c4908bf9b`.
Original SHA-256: `ac3e0223ebf6e4245a41a90b3f3ad511527f2c217068163140b69c0ccf576eb8`.
Preserved without re-encoding. The neutral first-look copy contains identical bytes.
