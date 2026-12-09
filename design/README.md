# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Choose the artwork

This table records the visual decisions for new illustrations. A linked element has reusable artwork. Plain text names a design we can draw when needed. Links marked “example” show how an idea has been used.

| Concept | Element | What to preserve |
| --- | --- | --- |
| Agent | [Robot](characters/robot.png) · [Open head](characters/robot-open.png) | The whole robot is the AI worker. Open the cap to show where the model fits. Keep the cream enamel, navy cap, brass eyes and gold flower. |
| Large language model (LLM) | [Clockwork brain](objects/model.png) | The mechanism inside the robot represents the model that generates a reply or requests an action. |
| Different models | [Ivory](objects/model.png) and [jade](objects/model-jade.png) clockwork brains | Swap the mechanism, keeping the connector, worker, harness, task and effort setting fixed. Label the difference the reader should notice. Color and gear count carry no ranking. |
| Reasoning effort | [Brass dial](objects/effort-dial.png) on the brain | Keep the brain, harness and inputs fixed. Add an editable pointer and ticks. Turn the pointer to show how much computation the model can use for reasoning. The dial predicts neither time nor correctness. |
| Harness | [Brown](objects/apron.png) and [blue](objects/apron-blue.png) aprons | The software prepares context, applies permissions, coordinates tool calls and returns results. Keep the brain fixed and show a real difference between harnesses. Leave pockets empty. Colors identify alternatives on the page only. |
| Session | Personal journal with a ribbon bookmark | The bookmark tracks where the worker left off. Only selected passages reach the desk for a particular request. |
| Context window | [Desk](objects/desk.png) | The edge of the green writing surface sets the capacity. A larger desk can hold more without adding any information. |
| Context | Materials on the desk | Show what the model receives for this request. [Tied notes](objects/notes.png) hold the task and selected conversation. The model can still miss a detail on the desk. |
| Tokens | [Blank tile](objects/token.png) | Place one tile per token on the desk. Typeset the pieces separately using the chosen tokenizer, including spaces and punctuation. [“The cat naps.” takes five tiles in this example.](../book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/research.md#exact-splits-used-in-the-guide) |
| Retrieval | [Filing cabinet](objects/cabinet.png) and [loose page](objects/passage.png) | The cabinet holds retrievable sources. Match the page's flower to its folder. A copy can reach the desk while the source stays in the drawer. The cabinet includes an owl. |
| Instructions | Posted workshop rules | Show guidance that applies across tasks. A sign can tell the worker to ask before opening a drawer. |
| Skill | Illustrated procedure handbook | Show how to do one repeatable job in steps. Open the book when needed. For example, it can explain how to take a night photograph. |
| Tool | A working instrument | Choose the instrument that performs the action. The camera takes the photo. |
| Permission | Key and matching lock | The lock controls access. Change who holds the key while the posted rule stays the same. |
| Standard | Approved pattern or specification | Show what a satisfactory result must match. |
| Template | Reusable stencil | Show the starting shape the worker can copy. |
| Validation and evidence | Measuring instrument and inspection record | The instrument performs the check. The record preserves what it found. |
| Work order | Numbered card ([example](references/workshop-and-factory.webp)) | Follow the outcome, limits and acceptance check from the board to the worker. Azure DevOps (ADO) is the project office and Azure Boards tracks the work item. |
| Data lake, lakehouse and warehouse | [Shoreline](places/lake-lakehouse-warehouse.png) | Follow the mountain picture from the lake to the lakehouse. Both buildings have an open ledger because both support table queries. The shore compares choices, with no required order. |

The [earlier agent loop](../book/01-the-worker/03-tools-and-agent-loop/05-from-model-to-agent/01.08-model-to-agent.png) uses a person for the model. In new illustrations keep the robot for the agent and the brain for the model. Use a literal diagram when it explains the relationship more clearly.

## Where does an edit land?

![Two drafting boards flank a shared archive. Both show the same doorway. Only the left drawing has a gold lantern. Measuring tools and a checklist hang above the open album.](places/workshop.png)

The **worker** builds the **product** inside the **workshop**. The whole room equips the worker. The green desk shows what the model sees in one request.

Each **[Git worktree](https://git-scm.com/docs/git-worktree)** is a drafting board with its own files and staging area. It can hold both the product and part of the workshop. Here the guide files, instructions, procedures and check scripts travel together. The installed tools, connected services and permission to publish come from outside the checkout.

The **repository** is the shared archive. The open album shows details from committed versions. A commit records the snapshot you staged.

Ask where the lantern appears after one agent draws it. Only the left board changes. Even after a commit adds it to the album, the right board keeps its drawing. Give parallel agents separate worktrees for independent edits. They can still share a database or a deployment target.

## Draw the page

- **References.** Match the [original identity](references/reasoning-effort-slide.webp), [technical comparison](references/parquet-slide.png) and [scenic illustration](references/data-lake-slide.webp). The [workshop and factory](references/workshop-and-factory.webp) illustrates flow. The [early slides](references/chapter-01-original-slides.png) are historical context. Only the first three set the visual standard.
- **Finish.** Compare the main teaching objects with the owl at reading size. Give them the same care in ink contours, watercolor, lighting and texture. Use warm parchment, dark serif titles and ink-blue text. Keep labels, quantities and connectors editable when assembling a page.
- **Backgrounds.** The [refined background](backgrounds/background-refined.png) has a corrected pen on the desk. The [original](backgrounds/background.png) remains the template default for reproducible builds.
- **Characters.** Choose the [default owl](characters/owl-shelf.png), [curious](characters/owl-shelf-curious.png) for a question, [alert](characters/owl-shelf-alert.png) for a detail, [excited](characters/owl-shelf-excited.png) for a discovery, [sleepy](characters/owl-shelf-sleepy.png) for reflection or [playful](characters/owl-shelf-playful.png) for an aside. All use the shelf viewport. The excited owl needs `transform="translate(127 40) scale(.91)"` for wing clearance. The cabinet already includes an owl, so omit the shelf when using it.
- **Assembly.** The [template](template.svg) positions the background, shelf and [takeaway scroll](objects/takeaway-scroll.png). It defines the paper panel, connector and arrowhead. The [assembler](../scripts/assemble_guide.py) embeds the [fonts](fonts/), template assets and PNGs referenced relative to a guide’s SVG. See [guide 01.13](../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-composition.json).

## Add an asset

Use [Create a design element](../.github/skills/create-design-element/SKILL.md) for standalone artwork. Keep one-off inputs in the relevant guide’s `source/` folder. When a visual decision changes, update its row here so the next session can recover it.

[Original assets](https://github.com/databiker/the-way-we-build/pull/163) · [Owl poses](https://github.com/databiker/the-way-we-build/issues/218) · [Pen correction](https://github.com/databiker/the-way-we-build/pull/241) · [Study and shore](https://github.com/databiker/the-way-we-build/pull/282) · [Robot and parts](https://github.com/databiker/the-way-we-build/pull/284)
