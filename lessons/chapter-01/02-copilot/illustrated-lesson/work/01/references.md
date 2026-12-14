# Choose a chat or a session

The [illustration brief](brief.md) pairs a general question about counting orders with a question about the rule our June report uses to count an order. The [working prompt](prompt.txt) records the composition and wording direction. The two scenes are alternatives. The open drawer marks the question that needs the reader’s files.

## Sources

The book source revision is `1a617feeb1fedd3945505af181a06a005c2a8297`. The [design menu](../../../../../../design/README.md) and [visual guide](../../../../../../docs/visual-guide.md) informed the selection. The supplied `../infographic-design.md` informed the comparison and phone layout.

| Linked original | Role | Git blob |
| --- | --- | --- |
| [design/characters/operator-thinking.png](../../../../../../design/characters/operator-thinking.png) | The Operator considers a general question. | `f4fe9aa45e365c491b94026254162e303fc56306` |
| [design/objects/cabinet.png](../../../../../../design/objects/cabinet.png) | The open drawer and resident owl mark the files for the report. | `86c9dff0582b94ceeaed2375cfd49bf0e1032583` |

Both transparent paintings retain their original proportions and bytes. The [editable SVG](01-start.svg) contains the text, paper and dividing rules. No image generation or product capture was used.

## Reproduce

Install Liberation Serif in regular, italic and bold. Run the following from `lessons/chapter-01/02-copilot/illustrated-lesson` with Inkscape 1.4 and the original files in their book locations.

```sh
inkscape work/01/01-start.svg --export-type=png --export-filename=01-start.png --export-area-page
```

The [export](../../01-start.png) measures 1122 × 1402 pixels. I checked the SVG links, the 13 editable lines of text and the paper color. I compared both subjects against the originals, inspected the export at 320 pixels wide and checked that the suggestions remained distinct in grayscale.
