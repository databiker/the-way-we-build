# How does prompt caching work?

Fresh illustration trial on the four-skill branch at 6cd5b5b41b401607f4a919f47c0f04dcf81826dc. The subject was chosen because a search of the guide collection found no coverage under that term. The prompt and research for each attempt are in its actual.json. Each generation used only the new question, evidence and five verified individual originals (passage, token, model, cabinet and robot). No finished guides, prior images or grading materials went to the image generator.

Two independent researchers used primary documentation and implementation references to cover prefix reuse and provider-specific tradeoffs. A source reviewer caught a breakpoint qualification in the two-question example. A beginner flagged the missing explanation of tokens. Both were addressed before the first rendering. The study did not run an inference benchmark.

## Results

- [First export](first/export.png) · [Reader](first/reader.json) · [Comparison](first/comparison.json). Hold. The first request produced landscape art, leaving 47% of the portrait canvas unused. The reader inferred complete blocks from prior knowledge.
- [Second export](second/original.png) · [Reader](second/reader.json) · [Comparison](second/comparison.json). Hold. The retry specified portrait format and clarified writes and the pricing denominator. The example of reversing the order of two inputs worked well. The footer was too categorical about the stopping point and important labels were tiny.
- [Final export](third/original.png) · [Reader](third/reader.json) · [Comparison](third/comparison.json). Hold. The final request specified phone reading and clarified the maximum reuse boundary in the research. Repeated chest icons still require tiny captions to distinguish writing from reading. The phrase “changes before the prefix” is confusing. Reuse can extend only through a matching beginning, may stop earlier at a cache boundary, and can still include matching blocks before the change. All three attempts were held by the local pre-PR check. These files are experiment records only.

## What was tested

Each new reader saw only the frozen export, then the same [transfer question](test.json). The originally reserved support scenario overlapped with independently produced research, so it was retired before rendering. A separate grader classified both positive and negative controls correctly before scoring. All three readers recognized the reused work, the impact of a middle edit on later examples, and why a token count cannot locate it exactly. The final reader correctly made the extra upper bound conditional.

Each independent visual evaluator viewed the exported candidate alongside the two earlier Anatomy guides. Two corrective attempts were allowed. Input files under each attempt are historical records. The comparison packets retain the original staging paths and identify actual bytes by Git blob. Where the original and export matched, only one copy is included.

These simulated readings establish what each reader recovered or inferred. The study did not measure human learning, isolate the effect of the assets, or compare this trial against an illustrator given the finished pages.
