# 02.15 · What is Delta Lake?

[Work order #109](https://github.com/databiker/the-way-we-build/issues/109) · [Guide](../README.md) · [Evidence](../research.md)

The reader can already total the three sales in the [Parquet file](../../09-what-is-a-parquet-file/). Delta Lake gives those files a table format. A writer can commit several file changes in one log entry. A reader uses the log to see a consistent table.

Start with the shop’s $90. Two tills send $10 and $25 in separate files. Could a query catch the total at $100? The file boundary and the transaction boundary can fall in different places. Keep both files and their arrival order fixed, but let the tills commit separately. The same $100 is now a perfectly good answer. An analyst who sees that subtotal can ask how the shop published the sales. Leave reconstructing versions, old files and retention to [the log guide](../../11-what-does-a-transaction-log-tell-us/).

## Composition

Use precise editable assembly. Align three named Parquet slips and their sales amounts with the entries in an open ledger. On the transaction log page, join “Add B” and “Add C” with a single brace marked “One commit”. Lead both changes to the same total on the report page. Blue picks out the original sales and gold the new pair. The report shows the sums a reader calculates. The log records file changes. The labels abbreviate the file paths and actions.

Inspected these original images in `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`. Follow the Parquet comparison for aligned values and the master for open space, paper and type. Reuse the approved background, default owl and shelf, takeaway scroll and fonts unchanged. The file tray, ledger, connectors and labels are original SVG artwork. No image generation was used.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Rebuild

Run from the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed. The temporary print file maps the font name and image links for Inkscape.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/10-what-is-delta-lake
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.15-composition.json" --out "$render/page.svg"
sed -e 's|<svg xmlns=|<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=|' \
    -e 's/ href=/ xlink:href=/g' \
    -e 's/font-family: Storybook, serif/font-family: "Liberation Serif", serif/' \
    "$render/page.svg" > "$render/print.svg"
inkscape "$render/print.svg" -o "$guide/02.15-delta-lake.png"
```
