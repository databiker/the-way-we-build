# Reading lesson two on the web

[Illustrated lesson](illustrated-lesson/) · [Reader evidence](reviews/) · [Build instructions](../../../site/README.md)

Two AI reviewers worked separately. One reviewed the reading experience on desktop. The other inspected the rendered HTML and exercised the two lessons in a browser. They assessed the site independently of the reader who answered the lesson questions.

## Findings and changes

The design reviewer scored the first web pass **27/32**. The pairing of the drawer and desk made the exception easy to follow. A four-row table let the reader compare the two runs without remembering the previous example. Readers could choose from four section links. The main obstacle was recognizing which row a value belonged to when reading the table without its visual layout.

| Finding | What changed | Retest |
| --- | --- | --- |
| F1 · Minor. The last question suggests there is another lesson ready. | The last available page identifies the end of the current chapter material. | The browser exposed the end note after lesson two. |
| F2 · A paragraph with one italic title looked like a caption. | Only a caption following a diagram receives the caption style. | Two captions and the ordinary paragraph beginning “Imagine the split” were checked separately. |
| F3 · The table lacked row headers. | The renderer marks the comparison’s first column as row headings. | The browser’s accessibility tree exposed all four. A real screen reader was not tested. |
| F4 · Returning from the chapter reopened the top of the lesson. | A reader who goes back to the chapter after scrolling now sees Resume. | Both lessons returned within two pixels of the prior position in all four layouts. |

The scores describe the initial assessment. There was no second scoring pass.

| Heuristic | Score | Finding |
| --- | ---: | --- |
| Status | 3 | F1 |
| Familiar language | 4 | |
| User control | 4 | |
| Consistency | 3 | F2 |
| Error prevention | — | No data entry or destructive action |
| Recognition | 3 | F3 |
| Efficiency | 3 | F4 |
| Visual hierarchy | 3 | F2 |
| Recovery | 4 | Diagram fallback and retry present. Failure simulation was outside the design review. |
| Help | — | No separate instructions required |

## Browser checks

The [browser checks](../../../site/check-storybook.html) passed for both lessons at 320 × 700, 390 × 844, 768 × 1024 and 1440 × 960. The reviewer checked heading focus, section links, image loading, page width, the five diagrams, zoom, fit, dialog closure and the return from the chapter. Keyboard tests verified Enter, Escape and focus return. The reviewer followed links between the two lessons in both directions and opened All guides.

The source detector reported three warnings and one advisory for lesson two, and two warnings and one advisory for lesson one. Both pages intentionally retain the full-width workshop scene, inset cover shadow and cloth texture. The text panel has its own padding. The new chapter question was legible at the existing line height. Browser evaluation was read-only, so there was no live detector overlay. The only console errors came from a browser extension.

The chapter preview uses the same lesson pages and plates as the Pages build. Its existing guide catalog uses full-resolution WebP copies to reduce the size of the private preview. The Pages build preserves the catalog PNGs.
