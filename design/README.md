# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Brief the illustrator

Follow the [illustration decision](../docs/decisions/illustration.md). The builder automatically supplies the [visual identity specimen](references/visual-identity.png). It shows the book’s paper, colors, type, ink and linework. The illustrator chooses one to four additional originals. The world overview is optional. Keep the composition free. Sample words and objects can be left out. Reserve finished pages for the evaluator. Use the menu to choose artwork and evaluate the result. Keep examples, layout suggestions and review notes out of the handoff.

## The workshop

![The worker reads a work order at the green desk. The owl watches from the filing cabinet, with the noticeboard, manuals, tools and inspection press within reach.](places/workshop.png)

The workshop shows how our characters, objects and surroundings fit together. Keep their meanings familiar and choose the perspective, scale, composition and level of detail that best explain the subject. A single open drawer can fill the page. Introduce new objects and places when they help readers understand something new.

The noticeboard holds standing instructions. The manuals contain skills and documentation. The rack holds available tools, and the inspection press checks the work.

## The factory

![A cutaway of one timber building with four specialized workshops around a shared stairway and dispatch desk.](places/factory.png)

The factory brings specialized workshops together to deliver an outcome. The workflow is the route a work order takes through those rooms. Show what each room contributes and what passes between them. One worker can move from room to room.

In this cutaway, the drawers belong to discovery, the drafting table to planning, the green workbench to building and the inspection press to validation. Choose the rooms and connections that suit the subject. Zoom in on a handoff or pull back to show different routes through the same building.

## Choose the artwork

| What you want to show | Use | What to preserve |
| --- | --- | --- |
| The AI worker | [Robot](characters/robot.png) | The whole robot represents the agent. Keep its cream enamel, blue cap, brass eyes and gold flower recognizable when the task changes. |
| The large language model (LLM) | [Clockwork brain](objects/model.png) | Show the model inside the robot or in a close-up. To compare models, swap this part and keep the task, apron and desk fixed. The gears are a metaphor for the model's role in choosing what to say or request next. |
| The harness | [Apron](objects/apron.png) | The apron identifies the software that coordinates model requests, tool calls and results. Show it separately to compare harnesses. Keep the pockets empty. |
| What the agent can retrieve | [Filing cabinet](objects/cabinet.png) | A folder holds source material. The drawer stays full when a passage is copied. The owl is part of this painting. |
| What fits in one model request | [Desk](objects/desk.png) | The green surface has an edge. Its size represents the context window. Its contents represent the current context. |
| How much room text takes | [Token tile](objects/token.png) | Repeat one tile per token on the green desk. Set the text separately. |
| What is already present | [Tied notes](objects/notes.png) | The task and selected chat take up room. Show exact token counts separately. |
| What retrieval adds | [Loose page](objects/passage.png) | Match the gold flower to the folder. Including the text gives the model a chance to use it, without guaranteeing it follows the rule. |

Use the transparent objects when one thing changes independently. Use a literal diagram when it makes the idea clearer.

## Draw the page

The overview is optional. The finished pages below are for comparison after rendering only.

- [The World of The Way We Build](references/the-world-of-the-way-we-build.png) establishes the recurring characters, objects and their meanings. Follow the gold flower from the work order to the desk, then see how specialized workshops share work under one factory roof.

- [Anatomy of an Agent](references/anatomy-of-an-agent.webp) shows how the model, harness and tools fit together in the whole agent.
- [Anatomy of an Agent Harness](references/anatomy-of-an-agent-harness.png) opens up one of those parts. The apron takes center stage, the callouts reveal its mechanisms, and the comparison shows where the harness meets the project. The execution loop fits in a small strip below.
- [Who Controls the Harness?](references/who-controls-the-harness.png) shows who can change what. The glass cover marks the runtime GitHub maintains, the sockets show what teams can configure, and the workbench holds what they build. Follow one connection from a hook event through a rule to a test script.
- [Anatomy of Context Engineering](references/anatomy-of-context-engineering.png) shows how subsystems work together over time. Follow a passage from the index to the desk, where it competes with recalled notes for space. See how a tool result changes the next call and where a missing fact could have dropped out.

- **Finish.** Compare the main teaching objects with the owl at reading size. Give them the same care in ink contours, watercolor, lighting and texture. Use warm parchment, dark serif titles and ink-blue text. Keep labels, quantities and connectors editable when assembling a page.
- **Background.** The template uses the [refined background](backgrounds/background-refined.png) with the corrected pen on the desk.
- **Characters.** Choose the [default owl](characters/owl-shelf.png), [curious](characters/owl-shelf-curious.png) for a question, [alert](characters/owl-shelf-alert.png) for a detail, [excited](characters/owl-shelf-excited.png) for a discovery, [sleepy](characters/owl-shelf-sleepy.png) for reflection or [playful](characters/owl-shelf-playful.png) for an aside. All use the shelf viewport. The excited owl needs `transform="translate(127 40) scale(.91)"` for wing clearance. The cabinet already includes an owl, so omit the shelf when using it.
- **Assembly.** The [template](template.svg) positions the background, shelf and [takeaway scroll](objects/takeaway-scroll.png). It defines the paper panel, connector and arrowhead. The [assembler](../scripts/assemble_guide.py) embeds the [fonts](fonts/), template assets and PNGs referenced relative to a guide’s SVG.

## Credit a factory example

When a guide teaches a specific workflow from Peli’s Agent Factory, give readers the source on the illustration itself. Use a scalloped golden factory-tour ticket reading **From Peli’s Agent Factory**, with **GitHub Next** and the workflow name underneath. Keep the wording legible at reading size. Label invented examples separately and link the original workflow and factory account in the guide. Reserve this ticket for guides built around a documented example from that factory. The ticket is our editorial credit.

[See the ticket on the Duplicate Code Detector guide](../guides/when-does-matching-code-belong-together/when-does-matching-code-belong-together.png)

## Add an asset

1. Check whether an existing image already serves the idea. Keep the finished page beside its guide and one-off inputs in that guide’s `source/` folder. Store each shared original here once.
2. Start with the actual reference images. Keep the recognizable detail, preserve original bytes and show the new artwork in context. For a recurring idea, show what changes when one detail changes.
3. Follow the [visual review procedure](../docs/visual-guide.md#production-and-visual-acceptance). Record the source revisions, example and independent reading in the PR. Keep experiments and review renders there. Update this page with the asset’s use and limits. Get human approval before replacing shared art.

[Original assets](https://github.com/databiker/the-way-we-build/pull/163) · [Owl poses](https://github.com/databiker/the-way-we-build/issues/218) · [Pen correction](https://github.com/databiker/the-way-we-build/pull/241)
