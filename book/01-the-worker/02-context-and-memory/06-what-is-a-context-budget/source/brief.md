# Illustration brief · Guide 01.23

The learner knows what enters context and how relevant source excerpts are retrieved. The new idea is to plan how a finite window is shared: input leaves room for generation. The assigned answer is: a context budget is a plan for allocating the available token capacity among instructions/task, selected history, supplied evidence and generation, with any reasoning accounted for according to the chosen model/runtime.

Show one synthetic 10,000-token window in two cases, as hand-painted open accounting folios with tangible document stacks. Same instructions/task: 1,000. Same selected history: 2,000. Whole report evidence: 6,000, leaving 1,000 for generation. Selected relevant evidence: 4,000, leaving 3,000 for generation. The task asks to explain July's approved churn rule. Retain the rule and its approval when selecting evidence; excluded unrelated pages stay available. Counts are invented allocations, not tokenizer measurements or a product limit. Generation room includes any model reasoning plus the visible answer; maximum output remains a separate limit explained in prose. Do not imply a universal allocation or a performance experiment.

The picture must answer the question unaided through its shared capacity, arithmetic and two different generation spaces. The next guide owns the detailed effects of oversized context; later management methods and memory can wait.

## Production route and references

Complete page generated with built-in image generation. Actual master `design/references/reasoning-effort-slide.webp` and technical original `design/references/parquet-slide.png` supplied as references; all three approved originals opened first. Reference revision: `da2f6f53f9c32930bbee71e66c16063e7d33803d`. Preserve output bytes unchanged. The flattened publication image has no editable layers; this brief and canonical Markdown preserve authoring intent and text.

## Exact image copy

Title: What is a context budget?
Subtitle: Plan the input and leave room to generate.
Top note: One illustrative window: 10,000 tokens
Left heading: Whole report
Right heading: Selected evidence
Both: Instructions + task · 1,000; Selected history · 2,000
Left: Retrieved report · 6,000; Input total · 9,000; Room for generation · 1,000
Right: Relevant excerpts · 4,000; Input total · 7,000; Room for generation · 3,000
Task note: Explain July's approved churn rule.
Left note: Unrelated pages consume space.
Right note: Keep the rule and its approval.
Footnote: Invented counts. Generation includes reasoning where applicable and the answer.
Takeaway: Every input token uses space that generation could need.
