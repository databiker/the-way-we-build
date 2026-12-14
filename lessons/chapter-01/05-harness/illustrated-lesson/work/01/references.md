# Who opens the file?

[Illustration brief](brief.md) · [Drawing instructions](prompt.txt) · [Editable drawing](01-harness.svg) · [Published figure](../../01-harness.png)

The figure follows one request to read `June/rules.txt`. The harness checks permission, calls the tool on approval and can give the returned text to the model on its next call. The short brass branch shows where a refusal ends the process.

## Original artwork

All three transparent PNGs come from revision `1a617feeb1fedd3945505af181a06a005c2a8297` of the book. The SVG links the originals at their repository paths.

| Original | Meaning in this figure |
| --- | --- |
| [design/objects/apron.png](../../../../../../design/objects/apron.png) | The harness coordinates the request and the read. |
| [design/objects/model.png](../../../../../../design/objects/model.png) | The model requests a read and may receive the text on the next call. |
| [design/objects/passage.png](../../../../../../design/objects/passage.png) | The loose page represents the text returned by the tool. |

[Design notes](../../../../../../design/README.md) and the [visual guide](../../../../../../docs/visual-guide.md) supplied the object meanings and visual conventions. The supplied `infographic-design.md` informed the sequence and legibility checks.

## Reproduction

Run the following command in this directory with Inkscape 1.4 and Liberation Serif installed. Keep the linked artwork in its original location.

```sh
inkscape 01-harness.svg --export-filename=../../01-harness.png
```

The full page exports at 1122 × 1402 pixels. At 320 pixels wide, the two upper arrows carry the question and the request in opposite directions. The longer return arrow points back to the model. The smallest lettering corresponds to approximately 14 pixels at that width.
