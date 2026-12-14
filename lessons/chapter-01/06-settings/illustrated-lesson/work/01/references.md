# Which folder is selected?

[The illustration brief](brief.md) supplies the sample order, the two rules and the selected folder. [The drawing instructions](prompt.txt) describe the layout. The editable source is [01-settings.svg](01-settings.svg).

## Artwork

Source revision `1a617feeb1fedd3945505af181a06a005c2a8297`.

- [Thinking Operator](../../../../../../design/characters/operator-thinking.png) is the sole linked image. Its original transparent PNG appears at the lower right, cropped by the page edge. SHA-256 `e1fec9740b390ccec26160de9e81f26fb6a8cd98787c98f74903bd416cdeaae4`.
- [Filing cabinet](../../../../../../design/objects/cabinet.png) served as a visual reference for the folder tabs.
- [Design language](../../../../../../design/README.md) and [illustration guidance](../../../../../../docs/visual-guide.md) informed the choice of pose, ink and paper. The supplied `infographic-design.md` informed the comparison and reading order.

The timeline, two branches and paired folders are editable vectors. Each date sits above the rule that counts it. The check mark and word “Selected” identify the active folder even in grayscale.

## Reproduction

Run from this directory with Inkscape 1.4 and Liberation Serif installed. Keep the source in its original directory so the relative image link resolves.

```sh
inkscape 01-settings.svg --export-width=1122 --export-height=1402 --export-filename=../../01-settings.png
```

Checked [the exported diagram](../../01-settings.png) at full resolution and 385 pixels wide. The title fits the page and the selection label sits on dark green. The branch lines clear both sides of “This computer.”
