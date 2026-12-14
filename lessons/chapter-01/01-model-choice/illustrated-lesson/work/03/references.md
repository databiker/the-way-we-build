# What’s the hard part?

The illustration uses precise SVG assembly. The editable layout is [03-choosing.svg](03-choosing.svg). [prompt.txt](prompt.txt) contains the production directions and final copy. The source revision for the original artwork is `a53776e28e0f4952536661adbc626bc4d1a9381e`.

## Original artwork

Each entry is linked directly from the SVG and retains the original proportions and transparency.

| Repository path | Role | SHA-256 |
| --- | --- | --- |
| [design/characters/operator-thinking.png](../../../../../../design/characters/operator-thinking.png) | The reader deciding what the task needs | `e1fec9740b390ccec26160de9e81f26fb6a8cd98787c98f74903bd416cdeaae4` |
| [design/objects/model.png](../../../../../../design/objects/model.png) | The model under consideration | `62501f0bb88a749cf1296d13c15496e87feda25e2985da292fd7e6a788610296` |
| [design/objects/passage.png](../../../../../../design/objects/passage.png) | A source that supplies a missing fact | `f26bcc0e59f122284ea26ef8af7e77b9b87220964c5ed526bd7638471fd5a3a4` |

The content comes from [brief.md](brief.md). Design guidance came from [design/README.md](../../../../../../design/README.md), [docs/visual-guide.md](../../../../../../docs/visual-guide.md) and the supplied `../infographic-design.md` relative to the repository root. The brass leads are original editable paths. The single socket connects possible choices of equal standing.

## Reproduction

Run from this directory with Inkscape 1.4 and Liberation Serif Regular and Bold installed. Keep the linked artwork in its repository paths.

```sh
inkscape 03-choosing.svg --export-area-page --export-width=1122 --export-height=1402 --export-filename=../../03-choosing.png --export-png-color-mode=RGB_8 --export-png-compression=9
```

The [export](../../03-choosing.png) is a lossless 1122 × 1402 RGB PNG. I inspected it at full size and at 320 px wide, checked that the three brass leads reach separate suggestions and confirmed that each linked file resolves. Foreground contrast against the paper measures 7.50 to 1 for forest, 11.17 to 1 for navy and 4.82 to 1 for dark brass.
