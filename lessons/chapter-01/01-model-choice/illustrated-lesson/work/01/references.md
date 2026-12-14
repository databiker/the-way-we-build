# One piece at a time

The production brief is [brief.md](brief.md). The drawing instructions are in [prompt.txt](prompt.txt). This figure uses precise SVG assembly with editable type, paths and a linked watercolor.

## Inputs

Book reference revision `a53776e28e0f4952536661adbc626bc4d1a9381e` applies to these repository paths.

- [design/objects/model.png](../../../../../../design/objects/model.png) is the original transparent 1254 × 1254 clockwork brain. It represents the model and is the only raster input. SHA-256 `62501f0bb88a749cf1296d13c15496e87feda25e2985da292fd7e6a788610296`.
- [design/README.md](../../../../../../design/README.md) establishes the brain’s meaning and the book’s visual language.
- [docs/visual-guide.md](../../../../../../docs/visual-guide.md) describes composition and reading-size inspection.

The supplied design notes at `../infographic-design.md` relative to the repository root informed the single continuous example. The two branches illustrate possibilities. The solid path follows one choice into the next prediction.

## Reproduction

Use Inkscape 1.4 (e7c3feb100) with Liberation Serif Regular, Italic and Bold installed. From the repository root run

```sh
cd lessons/chapter-01/01-model-choice/illustrated-lesson/work/01
inkscape 01-prediction.svg --export-type=png --export-filename=../../01-prediction.png --export-png-color-mode=RGB_8 --export-png-compression=9
```

The [SVG](01-prediction.svg) resolves the artwork relative to its own directory. The [PNG](../../01-prediction.png) is an opaque 1122 × 1402 RGB export. Source links and unique IDs were checked. A 320 × 400 preview was inspected for type and arrow clearance.
