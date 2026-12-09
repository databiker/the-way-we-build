# 02.24 · What does a transaction log tell us?

[Work order #110](https://github.com/databiker/the-way-we-build/issues/110) · [Guide](../README.md) · [Evidence](../research.md)

The reader knows how the shop’s [two tills](../../10-what-is-delta-lake/) together brought sales to $125. The log records committed changes. Following file additions and removals tells us which files belong to a chosen version, including those the latest commit never mentions.

Keep the sales fixed. Combine the two closing files and a folder scan suddenly gives $160. Cleanup can bring that scan back to $125 without changing a sale. Now ask for the old report. The files that inflated the folder total were exactly the files needed to read version 1. A version number alone cannot guarantee a rerun. Leave retention settings, maintenance commands and shortcut targets for other questions.

## Composition

Use a precise editable diagram. Line up three versions, the changes recorded in the log, the resulting Parquet files and the sales totals on a single bound sheet. Carry the blue A slip down every row. Follow two gold slips into the wider D slip, keeping both amounts visible. Compare the final row with all four files still in a folder below it. The log column shows file actions only. The totals are calculated from the sales.

Inspected the original images under `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`. Use the master for ink, type and worn paper and the Parquet comparison for the alignment of labels and values. The approved refined background, curious owl and takeaway scroll are used unchanged in the kit viewports. The sheet, file slips, arrows and folder are original SVG artwork. No image generation was used.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Rebuild

From the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed, assemble the page. The temporary print file selects the [curious owl](../../../../../design/characters/owl-shelf-curious.png) and [refined background](../../../../../design/backgrounds/background-refined.png) and maps the font and image links for Inkscape.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/11-what-does-a-transaction-log-tell-us
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.24-composition.json" --out "$render/page.svg"
python3 - "$render" <<'PY'
from base64 import b64encode
from pathlib import Path
import sys

render = Path(sys.argv[1])
design = Path("design")
page = (render / "page.svg").read_bytes()
for old, new in [("characters/owl-shelf", "characters/owl-shelf-curious"),
                 ("backgrounds/background", "backgrounds/background-refined")]:
    original = b64encode((design / f"{old}.png").read_bytes())
    assert page.count(original) == 1
    page = page.replace(original, b64encode((design / f"{new}.png").read_bytes()))
page = page.replace(b'<svg xmlns=', b'<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=')
page = page.replace(b' href=', b' xlink:href=')
page = page.replace(b'font-family: Storybook, serif', b'font-family: "Liberation Serif", serif')
(render / "print.svg").write_bytes(page)
PY
inkscape "$render/print.svg" -o "$guide/02.24-transaction-log.png"
```
