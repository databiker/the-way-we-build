# The names in the menu

## Inputs

The source revision for the approved artwork and repository guidance is `a53776e28e0f4952536661adbc626bc4d1a9381e`.

- [Clockwork brain](../../../../../../design/objects/model.png) · `design/objects/model.png`. The SVG links this transparent original once and places three equally sized instances. Its SHA-256 is `62501f0bb88a749cf1296d13c15496e87feda25e2985da292fd7e6a788610296`.
- [Operator thinking](../../../../../../design/characters/operator-thinking.png) and [Operator inspecting](../../../../../../design/characters/operator-inspecting.png) were previewed as options. Neither appears in the artwork.
- [Brief](brief.md), [design menu](../../../../../../design/README.md), [visual guide](../../../../../../docs/visual-guide.md) and the supplied `../infographic-design.md` relative to the repository root informed the layout. [Production instructions](prompt.txt) preserve the brief and assembly directions.

The label “Model developers” identifies the companies that develop the models. “Three Claude variants” identifies the names under Claude. The two sets of branches leave room for these labels.

## Reproduction

Run from this directory using Inkscape 1.4, Liberation Serif regular, bold and italic, and Python with Pillow 13.0.0. The [SVG](02-families.svg) is the editable master. Its image reference depends on the current directory structure.

```sh
inkscape 02-families.svg --export-area-page --export-width=1122 --export-height=1402 --export-png-color-mode=RGB_8 --export-filename=../../02-families.png
python - <<'PY'
from io import BytesIO
from pathlib import Path
from PIL import Image
from hashlib import sha256
target = Path('../../02-families.png')
original = Image.open(target)
assert original.size == (1122, 1402) and original.mode == 'RGB'
encoded = BytesIO()
original.save(encoded, format='PNG', optimize=True)
assert Image.open(BytesIO(encoded.getvalue())).tobytes() == original.tobytes()
if len(encoded.getvalue()) < target.stat().st_size:
    target.write_bytes(encoded.getvalue())
print(sha256(original.tobytes()).hexdigest())
PY
```

The decoded RGB SHA-256 for the illustrated page is `82ebd83684f711c7a54a466c982479f1988288bb3502673f34f19a54aabaf265`. Preview the [export](../../02-families.png) at 320 px wide to inspect the labels and follow the three connections from Claude.
