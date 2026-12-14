# Same model, one new line

[Illustration brief](brief.md) · [Composition instructions](prompt.txt) · [Editable source](01-model.svg) · [Lesson image](../../01-model.png)

## Sources

The book reference revision is `1a617feeb1fedd3945505af181a06a005c2a8297`.

- [Clockwork brain](../../../../../../design/objects/model.png) from `design/objects/model.png` is the only artwork used. The SVG links the original transparent PNG at its native aspect ratio. Its Git blob is `575f6bb6bd6ef66c361bd286a317e3b1cbf913e5` and its SHA-256 is `62501f0bb88a749cf1296d13c15496e87feda25e2985da292fd7e6a788610296`.
- The [design menu](../../../../../../design/README.md) and [visual guide](../../../../../../docs/visual-guide.md) establish the model’s identity and the book’s illustration style.
- The supplied `infographic-design.md` informed the two-column comparison. The question and local rule come from the brief. The two illustrative replies were written for the diagram.

## Reproduction

Install Liberation Serif in regular, bold and italic. Keep the artwork at the repository path above. Run this command from the directory containing this file with Inkscape 1.4.

```sh
inkscape 01-model.svg --export-area-page --export-filename=../../01-model.png
```

The PNG is 1122 × 1402 pixels. Its SHA-256 is `5c82a89294282495c605784ff2134a6122fd22e66b739c6d638bbb82a91bd65a`.

## Illustrator checks

I checked the exported image at widths of 320 and 390 pixels. The model’s brass gears and flower remain visible. Each example sits below its own input, and the shared heading identifies both as possible replies. SVG preflight passed the reference, text fit and contrast checks. The file uses literal colors for Inkscape compatibility.
