# 02.12 · What is a CSV file?

[Work order #106](https://github.com/databiker/the-way-we-build/issues/106) · [Guide](../README.md) · [Evidence](../research.md)

The reader knows what one row represents and has seen the shop’s June orders. A CSV file represents rows and columns in plain text. In this example a comma separates fields and a line break ends a record, except inside double quotes.

Give order 42 a shipping label with a surname first and a room number on the next line. Counting lines after the header suggests the shop lost an order on import. Read through the closing quote to see why there are only two orders and where the two boxes belong. A file preview can also look like a table, so distinguish the CSV under Files from a registered lakehouse table. Leave building that table and its storage format to later guides.

## Composition

Use precise editable assembly. The punctuation, placement of a physical line break and alignment of three arrows with their destinations carry the explanation. Compare a folded sheet marked `orders.csv` with the rows a CSV reader sees. Number the lines in the margin, align the header and first order with their counterparts, then gather the last two lines with a bracket. A gold wash follows the quoted text into one Label cell. Keep the original background, owl on its shelf, scroll and fonts from the approved storybook kit.

Inspected the three original images under `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`. The original Parquet comparison guides the wood frame, blue headings and gold emphasis. The diagrams are editable SVG. No image generation was used.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Rebuild

Run from the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed. The temporary print file refers to the fonts by their installed name and uses the legacy image link attribute.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/07-what-is-a-csv-file
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.12-composition.json" --out "$render/page.svg"
sed -e 's|<svg xmlns=|<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=|' \
    -e 's/ href=/ xlink:href=/g' \
    -e 's/font-family: Storybook, serif/font-family: "Liberation Serif", serif/' \
    "$render/page.svg" > "$render/print.svg"
inkscape "$render/print.svg" -o "$guide/02.12-csv.png"
```
