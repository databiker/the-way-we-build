# The study and the shore

**Visual vocabulary pilot · [#281](https://github.com/databiker/the-way-we-build/issues/281)**

Open [the two-page example](preview.html) in a browser from a local checkout. Uncheck **Include the passage**. Increase the window. What can the model read now? Check the passage again and watch the page and the ruler change together.

These are design examples for review. The [original visual references](../../../docs/visual-guide.md#canonical-oracle-set) remain the standard. The book and its reading order are unchanged.

## The Worker · The study

[See the larger window with the passage still filed](study/larger.png) · [See the original concept painting](study/concept.png)

![A tied bundle and a page with a gold flower lie on the desk. The matching folder stays in the cabinet. The ruler shows 300 tokens free.](study/preview.png)

| Reusable painting | What stays recognizable | What the reader can infer | Where the comparison stops |
| --- | --- | --- | --- |
| [Cabinet and owl](study/cabinet.png) | Oak drawers, brass handles, teal folder | These sources are within the agent’s reach. The original can stay filed when a passage is copied. | An open drawer does not mean the model has seen every file. Access depends on the agent’s tools and permissions. |
| [Desk](study/desk.png) | Green writing surface with a visible edge | One request has a finite context window. Its contents are the current context. | Location on the desk cannot predict what the model will notice or obey. |
| [Notes](study/notes.png) | Rust cord around a bundle | The task and included chat already take up room. | The bundle is selected material. A new request can include a different selection. |
| [Passage](study/passage.png) | Matching teal corner and gold flower | This passage came from the marked folder. The rest of the file can stay outside the request. | The mark identifies a source within this scene. It cannot establish that the source is current or correct. |
| [Ruler and labels](preview.html) | Exact divisions, named parts and a count for each | Tokens measure space taken by text. A larger window changes capacity. Retrieval changes the material available once the result enters the request. | Read quantities from the ruler. Paper area and number of pages do not measure tokens. |

For the next illustration, try [a fresh session](../../../book/01-the-worker/02-context-and-memory/10-what-changes-in-a-fresh-session/). Keep the cabinet, change the notes, and ask which earlier decision can still be recovered. Give the reader a reason to look back at the original file.

**Evidence** · [Context window](../../../book/01-the-worker/02-context-and-memory/01-the-size-of-the-desk/) · [Retrieval](../../../book/01-the-worker/02-context-and-memory/05-how-does-retrieval-work/) · [Context budget](../../../book/01-the-worker/02-context-and-memory/06-what-is-a-context-budget/)

## The Work · The shore

![An image, note and grid remain distinct in the lake. The lakehouse has files beside a ledger. The warehouse also has an open ledger.](shore/preview.png)

Use the [shoreline painting](shore/concept.png) as one connected scene. The reader can trace two details across it.

- **The mountain picture** is visible in the [lake](../../../book/02-the-work/02-data-storage/02-what-is-a-data-lake/) and in the file drawer of the [lakehouse](../../../book/02-the-work/02-data-storage/06-what-is-a-lakehouse/). That connects working with an original file to storing it in the lake. A repeated picture does not establish a physical copy.
- **The open ledger** appears in both the timber lakehouse and the brick [warehouse](../../../book/02-the-work/02-data-storage/03-what-is-a-data-warehouse/). Both support table queries. A grid drawn on a loose sheet only shows a file with rows and columns. The warehouse’s matching volumes suggest tables organized for recurring analysis.

Use positions to compare capabilities. Arrows along the shore would suggest an unnecessary sequence. The buildings do not specify separate storage systems, guarantee clean data or settle which product to use. A gold flower on a roof or spine is decoration here. Follow the matching objects when explaining the data.

## Make another illustration

1. **Name the prediction.** What would a reader expect if one thing changed? Check the guide’s research. Prefer a literal picture when the analogy cannot support the prediction.
2. **Choose the visual cue.** Find an existing object with that meaning. Keep its silhouette, materials, viewpoint and identifying detail. Identify one tempting wrong inference. Put both the cue and the limit in the existing brief.
3. **Paint at the owl’s level.** Open the original references and the relevant object together. Look for an ink contour with varied weight, layered watercolor, believable joinery and contact shadows. Small marks must survive at reading size. Keep labels, connectors, numbers and controls editable.
4. **Compose for the question.** Use transparent layers when an object must appear, move or disappear independently. Use a whole scene when a shared setting explains the relationship. Preserve the original bytes. Reuse the same source at each appearance. Reserve an unobstructed surface for changing content.
5. **Test the inference.** Show the picture to a fresh reader before explaining it. Ask what changed, what stayed the same and what they would predict in a nearby case. Compare the central objects to the owl at reading size. Record a misleading answer even if the art passes a visual check.

When a new object earns a recurring role, follow the [kit procedure](../README.md#produce-one-reusable-variation). Include a first use, a second use or contrasting state, its meaning and limit, source revisions and an independent reading. Keep one-off art with the guide. Obtain human approval before replacing shared artwork.

## Reuse and provenance

The four study PNGs have independent transparent backgrounds. The owl and ivy are part of the cabinet. The lamp and pen are part of the desk. The [HTML](preview.html) positions the layers relative to the desk scene and keeps the ruler, text and controls separate. The existing [SVG assembler](../../../scripts/assemble_guide.py) can embed the same PNGs via relative image references. The shore is one painting with editable captions outside it. The concept paintings are additional working references, outside the approved set.

- **Originals** · [Main at 55718eb](https://github.com/databiker/the-way-we-build/tree/55718eba9115079c92d3f506e6bf3f1d0ecb2e66/design). The initial study used the curious owl and the standalone “What’s on the agent’s desk?” pilot (PNG SHA-256 `5ba70f1b09e8af21c3584d6c59d6973cf7ab876cfc7e6d29cf068257df78525a`). The shore used the study and a reading-size view of the original Data Lake illustration. These explorations preceded the pilot.
- **Production** · [Source checkpoint](https://github.com/databiker/the-way-we-build/commit/2f8d691a86062570c942d63ec13f33154d5ce8e0). Each new transparent painting was separately generated with the actual study concept, master reasoning-effort image, Parquet reference and curious owl. The finished examples reuse the original refined background and bundled typefaces. No scene was cut into pieces.
- **Preview** · Open the HTML at a 1,000 px viewport. Capture the first and second articles for the two previews. For the alternate view, clear the passage, increase the window and capture the first article again. Both controls work independently. A static page remains readable without scripts. Only the previews are browser renders.

### Check or regenerate the previews

Reading the example requires only a browser. For repeatable checks use Python with Playwright and Chromium installed. Run from the repository root. Omit the output argument for checks alone. Set the environment variable `STORYBOOK_CHROMIUM` to use an existing Chromium executable.

```sh
python3 design/storybook/vocabulary/proof.py --out /tmp/storybook-proof
```

The check exercises the four combinations of passage and capacity at seven widths, then checks the static fallback. Inspect the three renders before replacing any previews. Browser checks can catch broken images, incorrect counts, mismeasured bars and horizontal overflow. A fresh reader still needs to check the visual inference.
