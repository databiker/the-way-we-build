# 02.22 · What is a key?

[Work order #104](https://github.com/databiker/the-way-we-build/issues/104) · [Guide](../README.md) · [Evidence](../research.md)

The reader can read a table and preserve an ID as text. A key is one or more columns that identify a row or refer to one. A candidate key identifies every row with no unnecessary columns. Choose one as the primary key. A foreign key points back to a unique key and may repeat.

Show two orders for one of two customers who share a name. Trace each order’s customer ID to the same customer row. A second match would make the order ambiguous, and no match would leave it unassigned. The reader should be able to explain why the repeated ID belongs on one side and would break the lookup on the other. Leave the choice of what each row represents to 02.23.

## Composition

Use one open shop ledger for the relationship. Show Orders on the left and Customers on the right. Put the two Customer ID columns beside the spine. Link both instances of 07 to the single customer 07, distinguish 12, and repeat the name Sam Lee. Label the two uses of Customer ID as foreign key and primary key. Keep exact type, highlights and paths editable so that neither line can accidentally pick the wrong Sam. Explain the choice among candidates in the guide.

Hybrid route, using the shared background, default owl and shelf, takeaway scroll and fonts unchanged. The original teaching layer is a single transparent watercolor ledger. Place the diagram over it and use the shared assembly script for the page.

Inspected the approved originals at `dd8567ed220ac048cc761abcc38661ec256bc62d` under `design/references/` before drawing. Supply the first two original files to generation.

- `reasoning-effort-slide.webp` · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` · identity.
- `parquet-slide.png` · `a512c26c7518fee1c7e415d1de3057bd8b8a3268` · technical comparison.
- `data-lake-slide.webp` · `00731137b50f0be68e1a4383d9bcbe93923b9c49` · inspected for scenic treatment only.

## Production and rebuild

The generation step received the master and Parquet originals listed above. Its output, `02.22-ledger.png`, is the original transparent spread with parcels and portraits. It contains no lettering. The diagram supplies the table, paths, role labels and emphasis. The composition file supplies the page text. The 1672 × 941 publication PNG is a separate render.

From the repository root, with the bundled Liberation Serif fonts installed, use the following commands. The temporary SVG uses the legacy image link attribute and the installed name of the same font for Inkscape 1.4.

```sh
guide=book/02-the-work/03-data-structures-and-file-formats/05-what-is-a-key
render=$(mktemp -d)
python3 scripts/assemble_guide.py "$guide/source/02.22-composition.json" --out "$render/page.svg"
sed -e 's|<svg xmlns=|<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns=|' \
    -e 's/ href=/ xlink:href=/g' \
    -e 's/font-family: Storybook, serif/font-family: "Liberation Serif", serif/' \
    "$render/page.svg" > "$render/print.svg"
inkscape "$render/print.svg" -o "$guide/02.22-key.png"
```
