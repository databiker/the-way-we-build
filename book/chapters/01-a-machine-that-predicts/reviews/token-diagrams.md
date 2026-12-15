# Pages 3 and 5 · Choosing and checking a token

**ACCEPT** for the [two diagrams and their text alternatives](https://github.com/databiker/the-way-we-build/commit/29b955d2eb08ad4848f15cdaeb80071915759659). The [generation loop](../generation.png) and [probability comparison](../probability.png) use the same three illustrative choices. The percentages are invented for the example. The existing chapter text, nine header scenes, takeaways and page 6 figure are unchanged.

## Image-only reading

A fresh model reader saw only the two illustrations at 720 and 342 pixels wide. We asked what each explained, which details or routes were unclear and how each read on a phone. The reader followed the generation loop and both selection methods. It identified one ambiguity.

> I briefly wondered whether the three choices represent the entire vocabulary or just the top three.

We limited the three choices explicitly to this example in both subtitles. We also labeled the open slot on page 3 and kept the fixed weights visible in step 2. We asked the same reader to check the four revised images for that ambiguity and flag any remaining issues.

> Both subtitles now make clear that the example has exactly three possible next tokens. The routes are easy to follow, though at phone width the subtitles, run captions, and stop conditions still take effort to read.

## Comparison with the chapter

A second model reviewer compared the two passages, the four renders and the approved [page 6 reference](../system.png). We asked it to check paths, labels, omissions, implied claims and visual consistency, with zoom available. It confirmed that only Continue loops back to the longer sequence and that the sampling example allows other outcomes. We asked for a separate check of the revised captions.

> **Both diagrams pass at 720 and 342 pixels.** The revised captions clearly limit the three choices to this example. “Next token goes here” resolves the question-mark ambiguity, and step 2 preserves the fixed-weights explanation. No clipping or overlap.

These checks cover the artwork. Human comprehension remains untested. The author approved the chapter preview. Keep zoom available for small labels.

## Reproduction

The [generation source](../generation.svg) and [probability source](../probability.svg) use the shared manual page, gear, owl and token artwork. The first also uses the desk and model. The second frames the window from [the rainy workshop scene](../scenes/05-the-same-answer.png). Inkscape with Liberation Serif reproduced both reviewed sizes and the 2,805 × 3,505 originals byte for byte.
