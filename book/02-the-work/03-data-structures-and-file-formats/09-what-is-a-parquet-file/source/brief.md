# 02.14 · What is a Parquet file?

[Work order #108](https://github.com/databiker/the-way-we-build/issues/108) · [Guide](../README.md) · [Evidence](../research.md)

The reader knows rows, columns, schemas and report filters. Parquet stores the values of each column together within a group of rows. A reader can use the file’s metadata to find the columns a calculation needs.

Can the shop keep just the column behind the one number on its sales report? Read down the gold Sales column for the total. For West alone, match the positions of the two West entries to their amounts. Swap the regions on the last two sales. The same gold column now supports a different West total. This gives the reader a way to test what a proposed export can safely leave out. Leave table versions and the workings of the transaction log to the following guides.

## Original whole page

Use the approved [Parquet comparison](../../../../../design/references/parquet-slide.png) intact. Each wooden tray holds the same three sales. The horizontal strips on the left become separate Customer, Region and Sales stacks on the right. The “Total sales?” arrow picks out the one stack needed for that question. The right panel also names compression and stored structure. The owl, lettering, paper, shelves and takeaway are part of this original flattened illustration.

Inspected these original images in `design/references/` at `b382e35bae99a152deb06e8bfc47c1db1fa2b6e5`.

- `reasoning-effort-slide.webp` · master identity · `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`
- `parquet-slide.png` · technical comparison and publication original · `a512c26c7518fee1c7e415d1de3057bd8b8a3268`
- `data-lake-slide.webp` · scenic treatment · `00731137b50f0be68e1a4383d9bcbe93923b9c49`

Copy the original PNG directly to [02.14-parquet.png](../02.14-parquet.png). Both files have the same 2,504,106 bytes. No image generation, editing or assembly is involved.
