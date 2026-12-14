# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Brief the illustrator

Choose the individual images that carry this lesson. Send those originals with the research and explain what each represents. For example, a guide about checking an agent’s answer might need the robot, the alert owl and the takeaway scroll. Use the design sheet to find your bearings. Add a finished page only when it demonstrates a specific technique the individual images cannot show.

The reader is the operator. Let them see the evidence and make the decision. A pencil marking a work order or two records laid side by side can put them at the bench. Bring in [the Operator](#the-operator) when seeing what he chooses or changes helps the reader make that decision.

When the reader needs to follow a relationship, give the illustrator one sentence of visual direction and leave the layout open. For example, “Follow two possible replies through the same grading rule so the reader can see why a true answer can still miss the lesson.”

When the owl has a practical insight, let it speak directly to the reader at the close. Choose a pose that fits the thought and make it clear who is speaking. A question like “What did you notice that the agent should check next time?” gives the reader something to try.

At review, compare the recurring details with the individual originals. Follow the [image-only reading procedure](../README.md#create-a-guide) before calling the page ready. Record the images actually sent and their revisions in the pull request alongside the independent reading.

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
| The human guiding the work | [Operator](characters/operator.png) · [Choose a pose](#the-operator) | Show what he decides, what evidence he uses and what changes as a result. |
| The AI worker | [Robot](characters/robot.png) | The whole robot represents the agent. Keep its cream enamel, blue cap, brass eyes and gold flower recognizable when the task changes. |
| The large language model (LLM) | [Clockwork brain](objects/model.png) | Show the model inside the robot or in a close-up. To compare models, swap this part and keep the task, apron and desk fixed. The gears are a metaphor for the model's role in choosing what to say or request next. |
| The harness | [Apron](objects/apron.png) | The apron identifies the software that coordinates model requests, tool calls and results. Show it separately to compare harnesses. Keep the pockets empty. |
| What the agent can retrieve | [Filing cabinet](objects/cabinet.png) | A folder holds source material. The drawer stays full when a passage is copied. The owl is part of this painting. |
| What fits in one model request | [Desk](objects/desk.png) | The green surface has an edge. Its size represents the context window. Its contents represent the current context. |
| How much room text takes | [Token tile](objects/token.png) | Repeat one tile per token on the green desk. Set the text separately. |
| What is already present | [Tied notes](objects/notes.png) | The task and selected chat take up room. Show exact token counts separately. |
| What retrieval adds | [Loose page](objects/passage.png) | Match the gold flower to the folder. Including the text gives the model a chance to use it, without guaranteeing it follows the rule. |

Use the transparent objects when one thing changes independently. Use a literal diagram when it makes the idea clearer.

## The Operator

The Worker carries out the task. The Operator sets the goal, decides how to judge the result and changes the workshop when the same problem keeps happening. The Owl helps the reader notice the lesson. Use only the characters the scene needs.

Keep the navy flower cap, large glasses and brown hoodie. The Operator is bald under the cap, with bare temples above the ears. His sandy blond mustache is lighter than the short, neatly trimmed beard along his jaw and chin. If the decision is already clear from a mark on a work order, leave him out.

| [Standing](characters/operator.png) | [Thinking](characters/operator-thinking.png) | [Building](characters/operator-building.png) |
| --- | --- | --- |
| <img src="characters/operator.png" width="150" alt="Operator watching with hands at his sides"> | <img src="characters/operator-thinking.png" width="150" alt="Operator resting a hand on his chin"> | <img src="characters/operator-building.png" width="150" alt="Operator using a screwdriver on a wooden car"> |
| Watch the Worker try a task. | Decide what would count as success. | Make a change to the workshop. |

| [Inspecting](characters/operator-inspecting.png) | [Explaining](characters/operator-explaining.png) | [Discovering](characters/operator-discovering.png) |
| --- | --- | --- |
| <img src="characters/operator-inspecting.png" width="150" alt="Operator examining a gear with a magnifying glass"> | <img src="characters/operator-explaining.png" width="150" alt="Operator holding a diagram and raising one finger"> | <img src="characters/operator-discovering.png" width="150" alt="Operator surprised by a flower sprouting from a gear"> |
| Check a result against a requirement. | Show how the parts connect. | Notice an unexpected result. |

Send the illustrator the individual pose that fits the moment. Adapt the prop to the work. For example, when the Worker folds a paper plane, the Operator can inspect the crease against the drawing. Keep both in view so the reader can judge the fold too. If several planes drift left, show him adding a center line to the template. The next time the Worker folds a plane, the guide is already there.

## Reading pages

Use one storybook reading-page shell for the publication: section title, an illustrated header, the explanation and its in-body teaching figures, a short takeaway with the owl and scroll, then the page-turn controls. Choose one or two existing assets that mean something to the section. The parchment, typography, borders, spacing, and takeaway treatment do not vary by subject. Decorative header art does not substitute for a mechanism diagram. Keep the takeaway in HTML text, not baked into artwork; it should preserve a central distinction supported by the section rather than add a new claim or force a practical recommendation. The chapter's `page-design.json` carries only artwork choices and takeaway text, not layout variants. Preserve source content and review changes to takeaway wording against it.

## Draw the page

The finished guides and design sheet below are optional references. Send any selected images with the research and creative instruction. Choose a layout that suits the question.

- [The World of The Way We Build](references/the-world-of-the-way-we-build.png) establishes the recurring characters, objects and their meanings. Follow the gold flower from the work order to the desk, then see how specialized workshops share work under one factory roof.

- [Anatomy of an Agent](references/anatomy-of-an-agent.webp) shows how the model, harness and tools fit together in the whole agent.
- [Anatomy of an Agent Harness](references/anatomy-of-an-agent-harness.png) opens up one of those parts. The apron takes center stage, the callouts reveal its mechanisms, and the comparison shows where the harness meets the project. The execution loop fits in a small strip below.
- [Who Controls the Harness?](references/who-controls-the-harness.png) shows who can change what. The glass cover marks the runtime GitHub maintains, the sockets show what teams can configure, and the workbench holds what they build. Follow one connection from a hook event through a rule to a test script.
- [Anatomy of Context Engineering](references/anatomy-of-context-engineering.png) shows how subsystems work together over time. Follow a passage from the index to the desk, where it competes with recalled notes for space. See how a tool result changes the next call and where a missing fact could have dropped out.

- **Finish.** Compare the main teaching objects with the owl at reading size. Give them the same care in ink contours, watercolor, lighting and texture. Use warm parchment, dark serif titles and ink-blue text. Keep labels, quantities and connectors editable when assembling a page.
- **Background.** The template uses the [refined background](backgrounds/background-refined.png) with the corrected pen on the desk.
- **Operator.** Choose [one pose](#the-operator) for the human action. Keep the evidence he’s looking at visible to the reader.
- **Owl.** Choose the [default owl](characters/owl-shelf.png), [curious](characters/owl-shelf-curious.png) for a question, [alert](characters/owl-shelf-alert.png) for a detail, [excited](characters/owl-shelf-excited.png) for a discovery, [sleepy](characters/owl-shelf-sleepy.png) for reflection or [playful](characters/owl-shelf-playful.png) for an aside. All use the shelf viewport. The excited owl needs `transform="translate(127 40) scale(.91)"` for wing clearance. The cabinet already includes an owl, so omit the shelf when using it.
- **Assembly.** The [template](template.svg) positions the background, shelf and [takeaway scroll](objects/takeaway-scroll.png). It defines the paper panel, connector and arrowhead. The [assembler](../scripts/assemble_guide.py) embeds the [fonts](fonts/), template assets and PNGs referenced relative to a guide’s SVG.

## Credit a factory example

When a guide teaches a specific workflow from Peli’s Agent Factory, give readers the source on the illustration itself. Use a scalloped golden factory-tour ticket reading **From Peli’s Agent Factory**, with **GitHub Next** and the workflow name underneath. Keep the wording legible at reading size. Label invented examples separately and link the original workflow and factory account in the guide. Reserve this ticket for guides built around a documented example from that factory. The ticket is our editorial credit.

[See the ticket on the Duplicate Code Detector guide](../guides/when-does-matching-code-belong-together/when-does-matching-code-belong-together.png)

## Add an asset

1. Check whether an existing image already serves the idea. Keep the finished page beside its guide and one-off inputs in that guide’s `source/` folder. Store each shared original here once.
2. Start with the actual reference images. Keep the recognizable detail, preserve original bytes and show the new artwork in context. For a recurring idea, show what changes when one detail changes.
3. Follow the [visual review procedure](../docs/visual-guide.md#production-and-visual-acceptance). Record the source revisions, example and independent reading in the PR. Keep experiments and review renders there. Update this page with the asset’s use and limits. Get human approval before replacing shared art.

[Original assets](https://github.com/databiker/the-way-we-build/pull/163) · [Owl poses](https://github.com/databiker/the-way-we-build/issues/218) · [Pen correction](https://github.com/databiker/the-way-we-build/pull/241)
