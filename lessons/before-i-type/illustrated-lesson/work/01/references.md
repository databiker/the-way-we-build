# Opening plate

The layout follows [the plate brief](brief.md), the [design menu](../../../../../design/README.md) and the [visual guide](../../../../../docs/visual-guide.md). The simplified drawing explains how to read a blank composer. The brass lines pair each control with its meaning. They carry no suggestion that a tool has run.

## Originals

The approved source revision for the artwork is `1e6846372c305678f78a5af1eefb0a152dcae95f` in `databiker/the-way-we-build`. The SVG links directly to these three unchanged PNGs. The table lists the Git blob identifiers for the actual files used.

| Original | Role on this page | Git blob |
| --- | --- | --- |
| [design/characters/operator-thinking.png](../../../../../design/characters/operator-thinking.png) | The Operator looks at the empty composer. | `f4fe9aa45e365c491b94026254162e303fc56306` |
| [design/objects/model.png](../../../../../design/objects/model.png) | The clockwork brain marks the model choice. | `575f6bb6bd6ef66c361bd286a317e3b1cbf913e5` |
| [design/characters/owl-shelf-curious.png](../../../../../design/characters/owl-shelf-curious.png) | The owl draws attention to what the controls leave unsettled. | `7ff4a77cf3dcb5c86a064b4897e748e37b073050` |

The [SVG](01-copilot.svg) contains editable lettering, drawn controls, brass leaders and a paper texture made with SVG filters. No image generation or screenshot was used. The assembly instructions are in [prompt.txt](prompt.txt).

## Reproduce the export

Make the repository’s [Liberation Serif Regular](../../../../../design/fonts/LiberationSerif-Regular.ttf) and [Bold](../../../../../design/fonts/LiberationSerif-Bold.ttf) available to Inkscape. Run the following from the repository root with Inkscape 1.4.

```sh
cd lessons/before-i-type/illustrated-lesson/work/01
inkscape 01-copilot.svg --export-area-page --export-width=1122 --export-height=1402 --export-filename=../../01-copilot.png
```

The final [PNG](../../01-copilot.png) measures 1122 × 1402 pixels. Its SHA-256 digest is `df443201b7f1bdfe879e65a85207029bfd9db275f3f80c36654344251d5f5cbd`.
