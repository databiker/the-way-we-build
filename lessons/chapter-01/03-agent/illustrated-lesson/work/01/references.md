# One missing letter

The local [illustration brief](brief.md) supplies the file paths, missing-file response and shipping rule. This is one possible sequence of read-only requests. The agent uses a name from the folder listing for its next request. The aligned, underlined **s** lets the reader check exactly what changed.

## Source artwork

The original files below come from revision `1a617feeb1fedd3945505af181a06a005c2a8297`. The editable [SVG](01-retry.svg) links to both transparent paintings. The instructions for this composition are in [prompt.txt](prompt.txt).

- [design/characters/robot.png](../../../../../../design/characters/robot.png) represents the agent.
- [design/objects/passage.png](../../../../../../design/objects/passage.png) holds the text returned by the successful read.
- [Liberation Serif Regular](../../../../../../design/fonts/LiberationSerif-Regular.ttf) and [Liberation Serif Bold](../../../../../../design/fonts/LiberationSerif-Bold.ttf) supply the type.

I followed the [design menu](../../../../../../design/README.md) and [visual guide](../../../../../../docs/visual-guide.md). I assembled the page directly in SVG using the existing paintings and vector marks.

## Reproduction

Keep the repository paths intact and install both typefaces. Run the following from this directory with Inkscape 1.4.

```sh
inkscape 01-retry.svg --export-filename=../../01-retry.png
```

The [exported PNG](../../01-retry.png) measures 1122 × 1402 pixels. I checked the composition at full size and at widths of 360 and 320 pixels. Both underlines sit directly under the extra letter. Inkscape measured all text inside the page, resolving the preflight checker’s estimated overflow warnings.
