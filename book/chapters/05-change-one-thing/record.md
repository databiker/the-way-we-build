# Chapter 5 · Change one thing

[Part I](https://github.com/databiker/the-way-we-build/issues/393) asks “What happens if I change something?” The four questions are [model and effort](https://github.com/databiker/the-way-we-build/issues/405), [window size](https://github.com/databiker/the-way-we-build/issues/431), [modes](https://github.com/databiker/the-way-we-build/issues/406) and [repeating the prompt](https://github.com/databiker/the-way-we-build/issues/412).

## Repeat the experiment

Run `python3 book/chapters/05-change-one-thing/replay.py` from the repository root and compare [the output](results.txt). The program reads the root and Chapter 3 headings, takes a prefix of a list of labeled passages and reports whether the exact root pair is present. Compare missing with clearer, missing with more room, added with expanded and added with focused. The punctuation request is recorded separately and cannot affect this selector. A Python condition gates a temporary file creation. The program inspects the resulting filesystem state before cleanup.

We can directly inspect the delivered passages here. This experiment cannot tell us how a proprietary client truncates a message, which model used a passage or how often a model would answer correctly. The opening is hypothetical. GitHub’s app and CLI documentation linked in the chapter was consulted on December 16, 2026. No authenticated Copilot client was used. No client build, routing trace, timing, credit or performance result is claimed. The live comparisons remain exercises. The position study concerns older models. It motivates checking the answer after checking inclusion.

## Design

The reading stand uses the four conditions more room, added, expanded and focused in that order. The other figures separate the decision to proceed from write access, and the instruction from the evidence and the check. The SVGs link to the original workshop objects and use the brass gradients from Chapter 4. Export with Inkscape at 2805 pixels wide.

The nine headers continue Chapter 4’s mountain and sailboat. The generation reference was `book/chapters/04-the-workshop/scenes/01-two-titles.png` on 62cd727. A single generated sheet, `generated_images/exec-470f4b89-e1ab-437f-b2cf-40575fd2b201.png` (3,831,075 bytes, Git blob 035c320857ada49c28162c1b3842a8f0fd549118), supplied the nine crops. The sheet is a working source outside the repository. The published PNG crops are 274 pixels high, smaller than Chapter 4’s originals. Use the hashes in page-design.json to verify the chapter copies.

## Review

Read the [technical and editorial decisions](reviews/text.md), [visual check](reviews/artwork.md) and [reader transcript and grading](reviews/reader.md). Reviewers were separate model sessions. The acceptance record binds the final reading materials, program, output and review evidence.
