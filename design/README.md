# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Choose the artwork

| What you want to show | Use | What to preserve |
| --- | --- | --- |
| What the agent can reach | [Filing cabinet](objects/cabinet.png) | Files can stay in the drawer while a passage is copied. The owl is part of this painting. |
| What fits in one model request | [Desk](objects/desk.png) | The green surface has an edge. Its size represents the context window. Its contents represent the current context. |
| What is already present | [Tied notes](objects/notes.png) | The task and selected chat take up room. Show exact token counts separately. |
| What retrieval adds | [Loose page](objects/passage.png) | Match the gold flower to the folder. Including the text gives the model a chance to use it, without guaranteeing it follows the rule. |
| Where files and tables belong | [Lake, lakehouse and warehouse](places/lake-lakehouse-warehouse.png) | Follow the mountain picture from the lake to the lakehouse. Both buildings have an open ledger because both support table queries. The shore compares choices, with no required order. |

Use the transparent objects when one thing changes independently. Keep the whole shoreline together when the relationship between places matters. Use a literal diagram when it makes the idea clearer.

## Draw the page

- **References.** Match the [original identity](references/reasoning-effort-slide.webp), [technical comparison](references/parquet-slide.png) and [scenic illustration](references/data-lake-slide.webp). The [workshop and factory](references/workshop-and-factory.webp) illustrates flow. The [early slides](references/chapter-01-original-slides.png) are historical context. Only the first three set the visual standard.
- **Finish.** Compare the main teaching objects with the owl at reading size. Give them the same care in ink contours, watercolor, lighting and texture. Use warm parchment, dark serif titles and ink-blue text. Keep labels, quantities and connectors editable when assembling a page.
- **Backgrounds.** The [refined background](backgrounds/background-refined.png) has a corrected pen on the desk. The [original](backgrounds/background.png) remains the template default for reproducible builds.
- **Characters.** Choose the [default owl](characters/owl-shelf.png), [curious](characters/owl-shelf-curious.png) for a question, [alert](characters/owl-shelf-alert.png) for a detail, [excited](characters/owl-shelf-excited.png) for a discovery, [sleepy](characters/owl-shelf-sleepy.png) for reflection or [playful](characters/owl-shelf-playful.png) for an aside. All use the shelf viewport. The excited owl needs `transform="translate(127 40) scale(.91)"` for wing clearance. The cabinet already includes an owl, so omit the shelf when using it.
- **Assembly.** The [template](template.svg) positions the background, shelf and [takeaway scroll](objects/takeaway-scroll.png). It defines the paper panel, connector and arrowhead. The [assembler](../scripts/assemble_guide.py) embeds the [fonts](fonts/), template assets and PNGs referenced relative to a guide’s SVG. See [guide 01.13](../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-composition.json).

## Add an asset

1. Check whether an existing image already serves the idea. Keep the finished page beside its guide and one-off inputs in that guide’s `source/` folder. Store each shared original here once.
2. Start with the actual reference images. Keep the recognizable detail, preserve original bytes and show the new artwork in context. For a recurring idea, show what changes when one detail changes.
3. Follow the [visual review procedure](../docs/visual-guide.md#production-and-visual-acceptance). Record the source revisions, example and independent reading in the PR. Keep experiments and review renders there. Update this page with the asset’s use and limits. Get human approval before replacing shared art.

[Original assets](https://github.com/databiker/the-way-we-build/pull/163) · [Owl poses](https://github.com/databiker/the-way-we-build/issues/218) · [Pen correction](https://github.com/databiker/the-way-we-build/pull/241) · [Study and shore](https://github.com/databiker/the-way-we-build/pull/282)
