# 02.06 · What is a shortcut?

[Work order #111](https://github.com/databiker/the-way-we-build/issues/111) · [Guide](../README.md) · [Evidence](../research.md)

A OneLake shortcut points to a storage location. Our reader has already looked up ID 17 through the [SQL analytics endpoint](../../../02-data-storage/07-what-is-a-sql-analytics-endpoint/) and knows a Delta table has a log and data files. Here the reader needs to find the table that supplies the answer.

Keep the two rows and change just one letter. The source owner corrects Ava to Eva. A later lookup through the shortcut can return Eva while the local copy still says Ava. Counting rows misses the disagreement. Ask which table supplied an envelope that still says Ava. The address on the envelope alone cannot establish the cause. Check the actual target before asking anyone to repeat a correction. Leave identity configuration, shortcut creation and deeper source history for later.

## Composition

Use a precise editable relationship diagram. Two file jackets carry the workspace and lakehouse names. A single ink arrow crosses from the shortcut to the target. Align both occurrences of `Tables/dbo/Customers` and put the two stored lists below them, with the changed name in the same position. The shortcut is a lookup, never a third stored list. Make the labels and values large enough to distinguish a single letter at reading width. The jackets group the addresses and are not Fabric interface artwork.

Inspected all three approved originals under `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`. Use the master’s paper, type and ink and the Parquet comparison’s aligned cells and highlighted values. Reuse the approved refined background, alert owl and scroll unchanged in the kit viewports. Draw the folders, slips, link and pointer as editable SVG. No images were supplied to generation because this route uses no image generation.

- `reasoning-effort-slide.webp` · identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenery · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Supporting capture

Microsoft Learn, [Edit or delete a shortcut](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/edit-delete-shortcut#edit-a-shortcut), “Edit a shortcut”. Retrieved the [original PNG](https://github.com/MicrosoftDocs/fabric-docs/blob/main/docs/onelake/shortcuts/media/create-onelake-shortcut/manage-shortcut.png) on 2026-12-09 via GitHub as base64, decoded once and verified the unchanged Git blob `2d462682de8aeeaa897f7f38af4bb8639345ac7c` (23,932 bytes, 336 × 538). At native width the three location labels are legible. The example shows a folder in SampleWarehouse, not our customer table or its workspace. No practice tenant capture was available.

## Rebuild

From the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed, assemble the page. The temporary print file selects the [alert owl](../../../../../design/characters/owl-shelf-alert.png) and [refined background](../../../../../design/backgrounds/background-refined.png) and maps the font and image links for Inkscape.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/12-what-is-a-shortcut
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.06-composition.json" --out "$render/page.svg"
python3 - "$render" <<'PY'
from base64 import b64encode
from pathlib import Path
import sys

render = Path(sys.argv[1])
design = Path("design")
page = (render / "page.svg").read_bytes()
for old, new in [("characters/owl-shelf", "characters/owl-shelf-alert"),
                 ("backgrounds/background", "backgrounds/background-refined")]:
    original = b64encode((design / f"{old}.png").read_bytes())
    assert page.count(original) == 1
    page = page.replace(original, b64encode((design / f"{new}.png").read_bytes()))
page = page.replace(b'<svg xmlns=', b'<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=')
page = page.replace(b' href=', b' xlink:href=')
page = page.replace(b'font-family: Storybook, serif', b'font-family: "Liberation Serif", serif')
(render / "print.svg").write_bytes(page)
PY
inkscape "$render/print.svg" -o "$guide/02.06-shortcut.png"
```
