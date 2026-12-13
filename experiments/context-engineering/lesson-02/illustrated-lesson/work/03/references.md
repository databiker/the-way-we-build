# Two searches

This is an editable SVG illustration for lesson 02. [The drawing brief](prompt.txt) is reproduced verbatim. The illustration uses the supplied paintings directly. There was no separate image generation prompt.

## Artwork

The shared paintings come from source revision `eaadd7efde62ba58473266114be1922ce77121be`. Paths in this table start at the repository root.

| Input | Use | SHA-256 |
| --- | --- | --- |
| [design/objects/passage.png](../../../../../../design/objects/passage.png) | One flower-marked passage. Both second-place entries reuse the same Rule drawing. Transparent washes distinguish the Help and Exception copies. | `f26bcc0e59f122284ea26ef8af7e77b9b87220964c5ed526bd7638471fd5a3a4` |
| [design/objects/desk.png](../../../../../../design/objects/desk.png) | The green desk holds the only passage still available after the cutoff. | `b872a6739b5744a24ff40f6f1cac096f240a861d36af05d379f03c9ee046e230` |
| [experiments/context-engineering/lesson-02/illustrated-lesson/work/02/diagram.svg](../02/diagram.svg) | Prior drawing in this lesson, identified by its working-copy hash. Its parchment, label styles, flower-marked slips, gold divider and rank type establish continuity. | `a423eaa07e92d7bbbb0a36f5d85685d32fb9a9727f4c1110af5df07ed6b88151` |

The branch connects a single query to two ranked pairs. The two branches that meet below Rule show that the same definition earned credit on both lists. The dashed line separates the winner from the two passages the reranker never receives. The positions are illustrative.

## Rebuild

Use Inkscape 1.4 with Lora Bold and Nunito Bold available to the system. From the repository root, run

```sh
cd experiments/context-engineering/lesson-02/illustrated-lesson/work/03
inkscape diagram.svg --export-filename=../../03-two-searches.png
```

The drawing uses a 350 × 679 viewBox and exports at 1050 × 2037 pixels. To check the page at reading size with ImageMagick, run the following commands in the same directory.

```sh
convert ../../03-two-searches.png -resize 350 /tmp/fusion-final-350.png
convert /tmp/fusion-final-350.png -colorspace gray /tmp/fusion-gray-350.png
```
