# 02.23 · What does one row represent?

[Work order #105](https://github.com/databiker/the-way-we-build/issues/105) · [Guide](../README.md) · [Evidence](../research.md)

The reader can use a key to trace orders 41 and 42 to customer 07. A table’s grain says what one row stands for in the business. Here the shop keeps one row per customer, one per order placed and one per customer per calendar month with orders. Counts differ because the units differ.

Give Sam a July order as well. Show June’s two orders combining into one monthly row, then July’s single order standing alone. The extra order lets a reader see how one month can look right even when the report adds a monthly total once per order. A correct match can still give the wrong sum. Leave product design, corrections and report formulas to later guides.

## Composition

Hybrid comparison on a single shop counter. Place one customer card, the order sheet and a monthly calendar side by side. Use a portrait for Sam Lee and set the same customer ID, 07, throughout. Trace orders 41 and 42 ($20 and $10) to June’s $30 and order 43 ($40) to July’s $40. Typeset the counts, dates, amounts and grouping marks in the editable diagram. The three counts should read as 1 customer, 3 orders and 2 customer-months. Reuse the approved background, owl on its shelf, scroll and fonts in the shared template.

Inspected the three original references at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5` under `design/references/`. The generation step received the master and technical comparison as image inputs.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment, inspection only · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

## Production and rebuild

The generated layer `02.23-shop-records.png` is one original 2172 × 724 transparent watercolor of a portrait card, clipped order sheet and calendar on a common ledge. The lettering, row highlights, bracket and arrows are editable in `02.23-diagram.svg`. The assembly script supplies the kit and page text. The publication PNG is a separate 1672 × 941 render.

Run from the repository root with Inkscape 1.4 and the bundled Liberation Serif fonts installed. The temporary print file uses the installed name of the same fonts and the legacy image link attribute.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/06-what-does-one-row-represent
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.23-composition.json" --out "$render/page.svg"
sed -e 's|<svg xmlns=|<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=|' \
    -e 's/ href=/ xlink:href=/g' \
    -e 's/font-family: Storybook, serif/font-family: "Liberation Serif", serif/' \
    "$render/page.svg" > "$render/print.svg"
inkscape "$render/print.svg" -o "$guide/02.23-row-grain.png"
```
