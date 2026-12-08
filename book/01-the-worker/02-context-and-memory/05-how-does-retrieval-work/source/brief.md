# Illustration brief · 01.22

Question: How does retrieval work?

Learner already knows that the current model request needs task-relevant evidence and a basis for trusting it. New idea: project knowledge becomes available by searching for candidate locations and returning selected source contents; a search index is a discovery aid, not a copy of the repository in every request. Search results can themselves contain useful excerpts. Read further when the returned information does not establish the answer or its authority.

Supported answer: a model working through an agent runtime can request file, text or semantic search, inspect results, read sources and follow references. The runtime returns tool output, which can inform the next model request. Relevance ranking does not establish approval. Our recommended verification is to inspect the source, revision and applicability. Product-specific search/index availability varies.

Picture: three illustrated parchment stages: find candidate records, read rule and approval, carry selected excerpts into next request. Maintain the July churn example from preceding guide 01.05. Actual synthetic records are in project-records/ and support the worked shell trace. Not a captured model run. The 30/60-day fragments are incomplete definitions.

What waits: retrieval scoring mathematics, implementing a vector database, complete tool-call mechanics, context budgets and durable memory.

Production: built-in image generation; complete flattened original storybook page. Actual master reasoning-effort-slide.webp and technical parquet-slide.png supplied as image references. All three originals inspected, including data-lake-slide.webp. Reference revision da2f6f53f9c32930bbee71e66c16063e7d33803d. No product screenshot is required for this mechanism.

Exact artwork content: title “How does retrieval work?”; subtitle “Find candidate records, read the sources, bring back useful evidence.”; task “Explain July's approved churn rule.” Stages “1 · Find candidates”, “2 · Read and verify”, “3 · Add to context”. Three alternative search methods: “Filename: churn*.md”, “Text: customer churn”, “Meaning: approved inactivity rule”. Candidate file labels churn-r1.md, churn-r2.md, approvals.md. Read documents r1 “60 days · superseded”, r2 “30 days”, approval “Data team approved churn-r2.md for July.” Selected sources flow into “Next model request” beside “Task + other context”. Shelf behind stays outside. Takeaway “Search finds candidates. Source evidence establishes what applies.”

Original-byte checkpoint: generated source /workspace/scratch/e0cbb239f483/generated_images/exec-169dc5ab-a882-4c90-8eb8-8e2f0e905905.png; copied unchanged to ../01.22-retrieval.png on branch work-order-66-retrieval. Byte length 2,783,631; original Git blob c1496ce87be8a0e9c86cab2e5ca82434df17cd29. No resizing or re-encoding. Final image follows exact requested text, with the more compact 30-day approval excerpts in the context folio.

Author self-check: opened complete original image at reading size; all three stages and source-to-context relationship are visible. Verified filenames, 60/30-day values, July supersession and r2 approval against fixtures. Search methods are alternatives, approval establishes applicability, other records remain outside, task/other context remains in request. Central papers, shelf, folio and magnifying glass retain the original storybook treatment. No screenshot or live product recognition is required. Independent acceptance remains pending; self-check establishes Illustrated draft only.
