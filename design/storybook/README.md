# Reusable storybook kit

Shared assets adopted through [PR #163](https://github.com/databiker/the-way-we-build/pull/163). The [approved originals](../references/) remain the visual acceptance references.

![Fixed background](background.png)

The kit separates fixed surroundings from the guide's teaching content. The existing assembly template uses the default parchment/desk/village background, upper-right owl/shelf, blank takeaway scroll, panel definition and bundled serif fonts. These are reusable defaults, not mandatory arrangements for every illustrated page. The owl is recurring visual identity; characters within a teaching diagram remain optional.

| Source | Purpose |
| --- | --- |
| [background.png](background.png) | 1672×941 parchment, edge ivy, lower-left desk and lower-right village. |
| [owl-shelf.png](owl-shelf.png) | Original transparent default owl, shelf, lantern and books. |
| [takeaway-scroll.png](takeaway-scroll.png) | Original transparent blank scroll, including both rolled ends. |
| [template.svg](template.svg) | Fixed placements, title/subtitle/takeaway, reusable panel and arrow definitions. |
| [fonts/](fonts/) | Bundled Liberation Serif regular/bold and its license; embedded in assembled SVG. |

The three PNGs were created with built-in image generation from the actual approved originals. They are derived artwork, not pixel extractions or replacements for those originals. Their original bytes are preserved. This is the editable assembly kit; human acceptance and merge were authorized in PR #163. New artwork follows the [illustration procedure](../../.github/skills/design-illustration/SKILL.md) and its [production routes](../../docs/visual-guide.md#production-routes). Use this kit for hybrid illustration (one original teaching scene plus approved surroundings) as well as precise editable diagrams. The first proof uses the default owl. Five reviewed shelf variations now have [placement notes and reading-size previews](variants/).

## Visual-language expansion

The [visual vocabulary pilot](vocabulary/) pairs reusable painted objects with their meaning, limits and example states. Try the desk with and without a retrieved passage, then look for the same file and ledger cues on the shore.

Follow the [visual standard](../../docs/visual-guide.md#variation-within-the-visual-language). The kit includes six owl expressions. Other variations have separate work orders.

| Variation | Use or planned work |
| --- | --- |
| Corrected background | Fix the awkward desk pen while preserving the parchment, desk and landscape treatment. |
| Owl pose set | Use the [reviewed variants](variants/) for attention, questions, reflection, discovery or a light aside. |
| Placement variants | Reviewed edge placements with sufficient space for the central teaching content. |
| Layout examples | Scene, comparison, sequence, annotated object and relationship diagram. |
| Shared teaching components | The template supplies the paper panel, arrowhead and directional connector described below. |

For each new reusable asset, record its source reference revisions, intended use, preview and independent visual acceptance before adding it to the approved kit. Keep original artwork intact. Prove the expanded kit on several distinct concepts rather than regenerating the entire collection.

## Teaching components

The editable [template](template.svg) defines these components. The [answer sequence](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-diagram.svg) shows them in use.

| Component | Use in the teaching diagram |
| --- | --- |
| Paper panel | Place a panel with `<use href="#panel" x="85" y="255" width="470" height="420"/>`. Add labels separately to keep them editable. |
| Directional connector | Draw a path with `<path class="storybook-connector" d="M565 456 H589"/>`. Change the path coordinates for a vertical step or return loop. The class supplies the line and the existing arrowhead. |
| Arrowhead | Apply `marker-end="url(#arrow)"` when a diagram needs the same tip with its own line treatment. |

The panel, blue line and arrowhead come from the original assembly proof in guide 01.13. Its five directional paths share the same stroke and tip. The guide retains its own geometry and labels.

## Produce one reusable variation

Open one issue for one named addition to the kit. A request can be as short as “Create a sleepy owl for quiet or reflective moments.” Identify the approved starting asset, what changes, and where a guide will use it. For a new pose, deliver a transparent PNG. For a new placement, reuse an approved PNG and deliver editable placement settings. A preview shows the asset in use.

1. Open the actual starting asset and the [master identity reference](../references/reasoning-effort-slide.webp). Record their paths and Git revision. Check the kit and open PRs for an existing candidate.
2. Make one candidate on the issue branch. For a pose, use the approved owl and master image as generation inputs. For a placement, position the existing asset on the approved background. Commit the reusable source first and link the commit from the issue so another session can resume there.
3. Render a reading-size preview using the existing assembly proof or a sample composition. For a pose set, use the same published guide and shelf viewport for each preview. Check that pixels outside the shelf area match the common baseline so differences in fonts or rendering do not obscure the comparison. Link the source and preview in one PR. Check the requested change, recognizable identity, transparent edges where applicable, and clearance for teaching content.
4. An independent visual reviewer opens the original references and the exact candidate. Record acceptance or a specific correction on the PR. On acceptance, add the asset path, intended use and example placement to the kit inventory in `design/storybook/variants/<name>.md`. Each variation owns its entry so sibling PRs can merge independently. Merge makes it available to future guides.

After an interruption, open the issue and linked branch. Continue from the latest committed source, preview or review finding. A missing preview calls for rendering the saved candidate. A review correction applies to that variation alone.

## Assemble one guide

Guide [01.13](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/README.md) proves the route. Its [composition JSON](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-composition.json) supplies editable copy and points to a [teaching-only SVG](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-diagram.svg). That layer uses the template's panel and arrow definitions.

From the repository root:

```sh
python3 scripts/assemble_guide.py \
  book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-composition.json \
  --out /tmp/01.13.svg
# Open the SVG directly, or export its publication PNG using the existing browser route:
npx --yes playwright@1.63.0 screenshot --viewport-size="1672,941" \
  file:///tmp/01.13.svg \
  book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/01.13-what-happens-when-a-model-answers.png
```

The screenshot command needs Playwright's Chromium installed (`npx --yes playwright@1.63.0 install chromium`). SVG assembly uses only Python's standard library and works offline. The assembled SVG embeds the original asset bytes and bundled fonts; keep temporary SVG/HTML comparison files outside Git. The committed PNG is a browser-rendered publication export, not an original generated image.

Use the template for shared placement and typography; change the guide's composition and diagram for its concept. Figma can edit or consume the source assets but is not required. Do not regenerate the shared surroundings per guide. If a new layout or owl pose is needed, make it a reviewed shared variant rather than an incidental change hidden inside one guide.

For a hybrid page, first compose the connected teaching scene for the space available, then embed the original scene as one guide-specific PNG in the teaching SVG; add editable labels or connectors only where useful. Use an appropriately transparent or visually integrated edge. Do not slice an existing page into separate crops merely to fit the template. The assembly script already supports this route. Choose a different approved arrangement or whole-page generation if the default layout weakens the explanation.

Store the composition, teaching diagram and its guide-specific images together in the guide’s `source/` folder. Export the finished image one level up beside `README.md`. A teaching diagram can include an illustrated PNG with an SVG `<image href="filename.png">`. Use a path relative to the diagram. Assembly embeds the original bytes so the exported SVG can travel on its own.

## Check consistency

```sh
python3 -m unittest discover -s scripts -p test_assemble_guide.py -v
python3 scripts/book.py --check
```

The tests verify deterministic SVG output, exact embedded PNG bytes and unchanged surroundings when guide copy changes. Two browser renders of the proof are also compared during PR validation. These checks establish reuse; independent image-capable review still judges teaching accuracy, readability and fidelity to the approved originals.

## Source provenance

Built-in generation used the approved reasoning-effort, Parquet and Data Lake originals at `93ae54e046ea62da436457fa918de10f61d50c6f`. The first two establish the desk/shelf identity; the Data Lake image is a supplementary composition reference.

| Asset | Original bytes | Original Git blob |
| --- | --- | --- |
| background.png | 1,986,459 | `fd94f20255cc6571a5812ddcd38be859ada61201` |
| owl-shelf.png | 1,783,182 | `ce145c6bc5a71554fcac10a8e72b4c584917dc21` |
| takeaway-scroll.png | 1,070,674 | `a93457b2da5cecef44a29c88c04cc907f3c2301d` |

Generation briefs: create a blank 16:9 parchment background retaining the master reference's ivy, desk and village while removing all content, owl/shelf and scroll; isolate the master owl/shelf/books/lantern as a single transparent default component; create a blank transparent scroll with both rolled ends and no labels or icons. Reuse these stored outputs unchanged. Transparency is preserved in both components. Template viewports exclude empty margins without rewriting the source PNGs.
