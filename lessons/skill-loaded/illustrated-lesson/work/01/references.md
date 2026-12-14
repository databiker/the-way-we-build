# References and reproduction

The original artwork and typefaces come from revision `86a737721b4bd10d0eefdff7749525954b5ae532`. Paths are relative to the repository root.

| Original | Role in the diagram |
| --- | --- |
| `design/characters/robot.png` | The whole agent, with its apron identifying the harness |
| `design/objects/model.png` | A close-up of the model that can request a search |
| `design/objects/desk.png` | The model’s context, with an empty outline for the passage in question |
| `design/characters/owl-shelf-curious.png` | The owl asks what evidence supports the answer |
| `design/fonts/LiberationSerif-Regular.ttf` | Body text |
| `design/fonts/LiberationSerif-Bold.ttf` | Headings, event names and the closing question |

The illustration follows `design/README.md` and `docs/visual-guide.md`. The [prompt](prompt.txt) reproduces the [brief](brief.md) and records the composition. The SVG draws the parchment, connectors, open outline and labels directly. No image generation was used.

## Render the page

Keep [01-skill.svg](01-skill.svg) in this folder so its relative image paths resolve. Make the two Liberation Serif fonts above available to Inkscape. From this folder, run the following command with Inkscape 1.4.

```sh
inkscape 01-skill.svg -o ../../01-skill.png
```

The [finished page](../../01-skill.png) measures 1122 × 1402 pixels. Two exports produced the same SHA-256 digest.

```
787ade44c08d390633b6e87021d41a9c3c275bec9d8bc898b23aa9d10eeb0e0a
```
