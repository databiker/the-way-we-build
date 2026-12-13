# Reader responses

The [unaided reading](../illustrated-lesson/lesson-reader.md) came first. Each [reserved prompt](evals.json) was sent separately, in order, without feedback. These are the same reader’s verbatim replies.

## Second prompt

The last recorded copy is in **search result #17’s `note` field**, before sorting. The sorter moves whole results, so reordering can’t strip the note from #17. The standard timing made it into the request, which makes me suspect the app copied only `text`. I’d first check how it builds the request and have it include `note` alongside `text` when present.

On a successful replay, I’d expect to see both sentences in the model input:

> Standard orders take 2 days. Allow 5 days for foil.

That would establish that the model received both timings. The trace stops before the model runs, so it can’t tell us whether the assistant will state both correctly.

The passage that guided me was in *Where to look next time*: “Compare the current source, the passages search actually returned and the exact request the app sent for that answer.” I used only the lesson and the trace, including the stated limit on what the sorter can do.

## Third prompt

The last recorded copy is now **the footnote in the shop guide**. The complete search results already lack the foil timing. I’d check whether the footnote was stored for search and whether search returned it with entry #17. Seeing “Allow 5 days for foil.” in the results before sorting would show progress. I’d then check that both timings reached the model input.

Moving #17 ahead of #12 won’t fix it. Neither result contains the foil timing, and the sorter can only change their order.

The relevant passage is in *Where to look next time* — “If search missed the exception, try fetching the neighboring passage with the match.” I used only the lesson and the trace. They tell me where the text is already missing, but they don’t tell me why.
