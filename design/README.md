# The Way We Build · Design language

Give readers a place they recognize and a detail they can follow. A gold flower on a folder and a loose page tells them where the passage came from. If the page disappears, they can see what the model lost even though the source is still available.

## Brief the illustrator

For an in-page diagram, start with the [workshop diagram reference](#workshop-diagrams). Choose the individual images that carry this page. Send those originals with the research and explain what each represents. For example, a page about checking an agent’s answer might need the Worker, a lantern and the inspection press. Use the design sheet to find your bearings. Add a finished page only when it demonstrates a specific technique the individual images cannot show.

The reader is the operator. Let them see the evidence and make the decision. A pencil marking a work order or two records laid side by side can put them at the bench. Bring in [the Operator](#the-operator) when seeing what he chooses or changes helps the reader make that decision.

When the reader needs to follow a relationship, give the illustrator one sentence of visual direction and leave the layout open. For example, “Follow two possible replies through the same grading rule so the reader can see why a true answer can still miss the lesson.”

Close each reading page with the [talking owl](#the-talking-owl). Give him a line that helps the reader notice something about the page they just read.

At review, compare the recurring details with the individual originals. Follow the [image-only reading procedure](../.github/skills/create-publication/review.md) before calling the page ready. Record the images actually sent and their revisions in the pull request alongside the independent reading.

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

Send the illustrator the individual pose that fits the moment. Adapt the prop to the work. For example, when the Worker folds a paper plane, the Operator can inspect the crease against the drawing. Keep both in view so the reader can judge the fold too. If several planes drift left, show him adding a center line to the template. The next time the Worker folds a plane, the center line is already there.

## Reading pages

Each page opens with a heading and an illustrated scene, followed by the explanation and any technical figures. The owl speaks just before the page controls. Use the shared reader to keep the paper, type, spacing and placement consistent across chapters.

Paint the relationship the reader should notice. Keep each original PNG in the chapter’s `scenes/` directory. Use a diagram within the explanation when readers need to trace a mechanism. In `page-design.json`, record the scene, its SHA-256 digest, alt text and takeaway for each heading.

## The talking owl

[<img src="characters/owl-speaking.png" width="560" alt="The owl speaks from a shelf beside a lantern, one wing raised toward the space for his words.">](characters/owl-speaking.png)

Write the `takeaway` as one or two short sentences the owl could say directly to the reader. He can point out a detail, make an observation or ask a question. Give him one idea from the passage and check that the page supports it.

On [page 5](https://databiker.github.io/the-way-we-build/#what-does-probabilistic-mean), three cards show the same answer and rain falls outside. The owl asks, “I could say ‘The sky is blue’ all day. Have you looked out the window?”

Use the [shared shelf artwork](characters/owl-speaking.png) once per reading page. The [reader](../site/storybook.html) places selectable text beside his wing on wide screens and above him on phones. Leave the bubble and words out of the illustration. Check both sizes with the longest line in the chapter.

## Workshop diagrams

Use [From prediction to dependable work](../book/chapters/01-a-machine-that-predicts/system.png) as the visual reference for diagrams inside a chapter. Send the finished image with the passage and the shared artwork for the subject. The [editable SVG](../book/chapters/01-a-machine-that-predicts/system.svg) shows how to assemble the illustration.

[<img src="../book/chapters/01-a-machine-that-predicts/system.png" width="560" alt="Chapter 1 workshop diagram showing the direct answer, tool permission check, evidence review and safe retry loop">](../book/chapters/01-a-machine-that-predicts/system.png)

Draw the mechanism directly on the chapter page. Leave the book name, chapter label, title, owl, flower ornament and paper frame to the surrounding design. Use a short subtitle only when the reader needs it to interpret the diagram. Prefer putting an assumption beside the step it affects.

In this example, follow the brass pipe from the clockwork brain. A direct answer bypasses the apron. A tool request passes through the permission check. Both reach the Operator for review. Only the retry pipe returns to the work order.

- Draw the relationship first. Use pipes for routes, junctions for branches and arrows for direction. Use the [gear bezel](objects/diagram-gear.png) to frame a meaningful step. Choose a different arrangement when the subject calls for a comparison or a cutaway.
- Use a transparent background, dark serif type, ink-blue labels and brass details. Let the content determine the figure’s height. Keep labels, numbers and connections editable. Preserve the high-resolution master for zoom.
- Check the paths at reading size. Ask a fresh reader to trace each branch, including where it stops. Check small labels on a phone and in the enlarged view.

## Draw the page

The examples below are visual references for the book. Send any selected images with the research and creative instruction. Choose a layout that suits the question.

- [The World of The Way We Build](references/the-world-of-the-way-we-build.png) establishes the recurring characters, objects and their meanings. Follow the gold flower from the work order to the desk, then see how specialized workshops share work under one factory roof.

- [Anatomy of an Agent](references/anatomy-of-an-agent.webp) shows how the model, harness and tools fit together in the whole agent.
- [Anatomy of an Agent Harness](references/anatomy-of-an-agent-harness.png) opens up one of those parts. The apron takes center stage, the callouts reveal its mechanisms, and the comparison shows where the harness meets the project. The execution loop fits in a small strip below.
- [Who Controls the Harness?](references/who-controls-the-harness.png) shows who can change what. The glass cover marks the runtime GitHub maintains, the sockets show what teams can configure, and the workbench holds what they build. Follow one connection from a hook event through a rule to a test script.
- [Anatomy of Context Engineering](references/anatomy-of-context-engineering.png) shows how subsystems work together over time. Follow a passage from the index to the desk, where it competes with recalled notes for space. See how a tool result changes the next call and where a missing fact could have dropped out.

- **Finish.** Compare the main teaching objects with the owl at reading size. Give them the same care in ink contours, watercolor, lighting and texture. Use warm parchment, dark serif titles and ink-blue text. Keep labels, quantities and connectors editable when assembling a page.
- **Background.** The reader uses the [refined background](backgrounds/background-refined.png) with the corrected pen on the desk.
- **Operator.** Choose [one pose](#the-operator) for the human action. Keep the evidence he’s looking at visible to the reader.
- **Owl in a scene.** Choose the [default owl](characters/owl-shelf.png), [curious](characters/owl-shelf-curious.png) for a question, [alert](characters/owl-shelf-alert.png) for a detail, [excited](characters/owl-shelf-excited.png) for a discovery, [sleepy](characters/owl-shelf-sleepy.png) for reflection or [playful](characters/owl-shelf-playful.png) for an aside. All use the shelf viewport. The excited owl needs `transform="translate(127 40) scale(.91)"` for wing clearance. The cabinet already includes an owl, so omit the shelf when using it.
- **Page ending.** Use the [talking owl](#the-talking-owl) for the takeaway.

## Add an asset

1. Check whether an existing image already serves the idea. Keep chapter-specific figures and their reproducible sources alongside the chapter. Store each shared original here once.
2. Start with the actual reference images. Keep the recognizable detail, preserve original bytes and show the new artwork in context. For a recurring idea, show what changes when one detail changes.
3. Follow the [visual review procedure](../.github/skills/create-publication/review.md). Record the source revisions, example and independent reading in the PR. Keep experiments and review renders there. Update this page with the asset’s use and limits. Get human approval before replacing shared art.

[Original assets](https://github.com/databiker/the-way-we-build/pull/163) · [Owl poses](https://github.com/databiker/the-way-we-build/issues/218) · [Pen correction](https://github.com/databiker/the-way-we-build/pull/241)
