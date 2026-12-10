# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Choose the artwork

| What you want to show | Use | What to preserve |
| --- | --- | --- |
| The AI worker | [Robot](characters/robot.png) | The whole robot represents the agent. Keep its cream enamel, blue cap, brass eyes and gold flower recognizable when the task changes. |
| The large language model (LLM) | [Clockwork brain](objects/model.png) | Show the model inside the robot or in a close-up. To compare models, swap this part and keep the task, apron and desk fixed. The gears are a metaphor for the model's role in choosing what to say or request next. |
| The harness | [Apron](objects/apron.png) | The apron identifies the software that coordinates model requests, tool calls and results. Show it separately to compare harnesses. Keep the pockets empty. |
| What the agent can retrieve | [Filing cabinet](objects/cabinet.png) | A folder holds source material. The drawer stays full when a passage is copied. The owl is part of this painting. |
| What fits in one model request | [Desk](objects/desk.png) | The green surface has an edge. Its size represents the context window. Its contents represent the current context. |
| How much room text takes | [Token tile](objects/token.png) | Repeat one tile per token on the green desk. Set the text separately. In [guide 01.14](../book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/research.md#exact-splits-used-in-the-guide), “The cat naps.” takes five tiles. Use the chosen tokenizer's split, including spaces and punctuation. |
| What is already present | [Tied notes](objects/notes.png) | The task and selected chat take up room. Show exact token counts separately. |
| What retrieval adds | [Loose page](objects/passage.png) | Match the gold flower to the folder. Including the text gives the model a chance to use it, without guaranteeing it follows the rule. |
| Reasoning effort | [Hourglass](references/reasoning-effort-slide.webp) | Keep the same model, desk and inputs. The hourglass stands for extra computation, with no guarantee of a better answer. |
| How an agent acts | [Model, tools and results](../book/01-the-worker/03-tools-and-agent-loop/05-from-model-to-agent/01.08-model-to-agent.png) | Follow the request and result in this earlier guide. It draws the model as a person. In new scenes the clockwork brain plays that role. The harness checks permission, coordinates the tool call and returns the result to the desk. |
| What someone asked for | [Work order](references/workshop-and-factory.webp) | Azure DevOps (ADO) is the project office. Azure Boards tracks the work item. When drawing a handoff, follow one numbered card from board to worker. Give it an outcome, limits and a check. |
| Where files and tables belong | [Lake, lakehouse and warehouse](places/lake-lakehouse-warehouse.png) | Follow the mountain picture from the lake to the lakehouse. Both buildings have an open ledger because both support table queries. The shore compares choices, with no required order. |

Use the transparent objects when one thing changes independently. Keep the whole shoreline together when the relationship between places matters. Use a literal diagram when it makes the idea clearer.

## Where does an edit land?

![Two drafting boards flank a shared archive. Both show the same doorway. Only the left drawing has a gold lantern. Measuring tools and a checklist hang above the open album.](places/workshop.png)

The **workshop** is the whole room. It gives a worker files to edit, tools, instructions, permission to act and ways to check the result. Keep the green desk for what the model sees in one request.

Each **[Git worktree](https://git-scm.com/docs/git-worktree)** is a drafting board with its own working files and staging area. The **repository** is the shared archive. The open album shows details from committed versions. A commit records the snapshot you staged.

Ask where the lantern appears after one agent draws it. Only the left board changes. Even after a commit adds it to the album, the right board keeps its drawing. Give parallel agents separate worktrees for independent edits. They can still share a database or a deployment target.

## Draw the page

For infographic inspiration, see how [Anatomy of an Agent](references/anatomy-of-an-agent.webp) connects parts to a working loop and [Workshop and Factory](references/workshop-and-factory.webp) traces a handoff, then choose a layout that suits your question.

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
