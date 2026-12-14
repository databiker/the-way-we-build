# Reading Part I on the site

[Chapter](README.md) · [Reader trial](reviews/) · [Build](../../site/README.md)

The cover opens Part I. The original three readings remain together as optional material. The former first reading is now worker.html. The next two retain lesson-2.html and lesson-3.html. The remaining four chapters in Part I are plans.

## Design and navigation

An independent design reviewer inspected the rendered HTML, template and three illustrations. A second reviewer checked the source with the pinned detector. The design review found that the report decision works and the illustrated language fits the book. The first pass scored 29 of 36 on the applicable design heuristics. This is a design judgment separate from the reader trial.

| Finding | Response |
| --- | --- |
| The model menu appears well before its illustration. | The second paragraph now offers a shortcut to the diagram. The original remains in the reviewed position. |
| The chapter leaf did not name the app. | It identifies GitHub Copilot. |
| The closing question suggested a chapter that is still being written. | Links name GitHub and identify the next question as a question. |
| The enlarged image had no recovery on failure. | The dialog now announces loading or failure and offers a retry. |
| The workshop scene repeated at the start of the reading. | The opening now reserves it for the chapter leaf. |

The independent detector pass flagged padding in the chapter and dialog, the inset shadow and the repeating texture. The text column has its own padding, buttons have a minimum height of 46 pixels and the frame and cloth are intentional. The final static scan still flags padding and shadow and advises about the texture. No visual defect could be established from these flags alone.

## Checks

The full build validated 31 guides. Seven site tests verified the new entry, accessible earlier readings, local routes, fragments, diagram paths, optional help and stale-review behavior. JavaScript syntax checks passed on the generated pages and the browser test page. The PDF proof was inspected separately. The website and the optional lookup note were outside the graded reading.

Local Chromium was missing. The independent rendered checks could not start. An alternative local display also failed to initialize. Live mobile rendering, focus, zoom, retry and the browser overlay remain unverified. The browser test page now includes the shortcut and focus return. Publication remains a separate decision.

Questions skipped: delegated design review.
