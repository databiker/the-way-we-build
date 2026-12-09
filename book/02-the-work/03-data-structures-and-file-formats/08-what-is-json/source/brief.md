# 02.13 · What is JSON?

[Work order #107](https://github.com/databiker/the-way-we-build/issues/107) · [Guide](../README.md) · [Evidence](../research.md)

The reader knows how to read a row and has seen two boxes on the [shipping file](../../07-what-is-a-csv-file/) for order 42. JSON is a text format for exchanging data. An object pairs names with values, and a value can itself be a list of objects.

The returns desk needs the ID of the 5 kg box. A search for `id` finds three answers. Find the weight first, then read the ID within the same braces. Reverse the list and the right box changes position but keeps its ID. Carry that distinction into a table with separate order and box columns. Leave tool setup, storage by column and table registration to other guides.

## Composition

Use precise editable assembly for the punctuation, nested groups and exact cell values. A packing slip and a large tied label share a parcel. Place two box objects inside the square brackets of `boxes`. Match the blue order ID and gold box IDs to the respective columns of the table. Keep the figures large enough to read individual quotes and braces. The shop assigns the labels and weights in this example.

Inspected the original images in `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`. Follow the Parquet comparison for the technical drawing and the master for type, ink, parchment and open space. Reuse the approved background, default owl and shelf, takeaway scroll and fonts unchanged. The parcel and diagram are original SVG paths and text. No image generation was used.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Rebuild

Run from the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed. The temporary print file uses the installed font name and the legacy image link attribute.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/08-what-is-json
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.13-composition.json" --out "$render/page.svg"
sed -e 's|<svg xmlns=|<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=|' \
    -e 's/ href=/ xlink:href=/g' \
    -e 's/font-family: Storybook, serif/font-family: "Liberation Serif", serif/' \
    "$render/page.svg" > "$render/print.svg"
inkscape "$render/print.svg" -o "$guide/02.13-json.png"
```
