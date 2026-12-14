# Hold the instruction still and change the context

We asked three fresh AI reviewers to read one file apiece and perform only the task inside it. Each got the same review instruction and the same opening from the [earlier lesson](../../../experiments/context-engineering/lesson-02/section.md). We wrote two possible briefs for this comparison. The opening is real. The briefs are illustrative.

## A · [Without a brief](a.md)

> Could you share your original request? The opening clearly shows how a search can find the right document yet miss a decisive exception. I need your brief to judge whether that’s the intended focus.

## B · [With a brief about learning context engineering](b.md)

> Partly. The missing exception illustrates how context shapes an answer, but the opening focuses on search. Next, show the agent’s context window with and without the footnote, then give readers an instruction they can reuse to check for exceptions.

## C · [With a brief about search](c.md)

> Yes. The test account shows how an accurate quote from the right document can still support the wrong answer. Next, trace the footnote through indexing, search results, and the model’s input to show where it can disappear.

## Try it

Predict what should change before sending each file as the task in its own fresh conversation. Keep your other settings the same. Check whether the first reviewer asks for a standard, whether the second sees a narrower topic and whether the third recognizes the stated goal. Each input file shows the exact task material the reviewer read. A host can also supply instructions and tools. These files do not expose a provider’s complete internal request.

One response per condition illustrates a dependency. To estimate reliability, repeat trials and check the reasoning against each brief.
