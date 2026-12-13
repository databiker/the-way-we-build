# The Way We Build

**The Way We Build is an illustrated field guide for the operator.** You’re the operator when you engineer how work gets done with AI. You decide what to build, how to organize the work, and how to tell whether the result serves the people who use it. You don’t need a computer science background to follow along.

Our aim is to develop capable operators. A good explanation helps you predict what will happen, try the work, investigate a surprising result and choose what to do next. You should be able to explain why your choice makes sense when the situation changes.

Start with the **product**. Who will use it, and what should it help them do? That tells you what **work** needs doing. Knowing what a **worker** can handle helps you choose a **method**. For example, you might ask one agent to follow a question through to delivery, or give a fresh reader the finished result to see what they understand on their own.

The **workshop** gives workers the tools, instructions, and examples they need. The **factory** connects workshops when work needs to move between them or run again. As the operator, you learn what to improve by looking at how people use what you built.

[Read the illustrated field guide](https://databiker.github.io/the-way-we-build/) from The Worker through The Work, The Workshop, and The Factory.

## Request a guide

Title the issue `[Guide idea] <question>` or `[Guide update] <question>`. Use three fields in the body.

**Link** — [Meet the Workflows: Issue Triage](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows/)

**Question** — What goes into one agentic workflow?

**Note** — I’m particularly interested in where agent judgment ends and deterministic execution begins.

## Create a lesson

For a subject explanation, chapter or illustrated lesson, follow [the lesson workflow](.github/skills/create-lesson/SKILL.md). Start with the reader’s question and stop at the requested deliverable. [See how the context engineering chapter fits together](experiments/context-engineering/lesson-plan.md).

The [website workflow](.github/skills/storybook-site/SKILL.md) renders the reviewed lesson using Option D. The cover opens the chapter or leads straight to the lesson. All guides opens the existing catalog.

## Create a guide

Run the [guide workflow](factories/create-guide.md) for a new question, [improve an existing guide](factories/improve-guide.md) or [discover new topics](factories/discover-guide-opportunities.md). For “Teach me about…” requests, [explore the subject](.github/skills/subject-exploration/SKILL.md), then write and test the [complete explanation](factories/create-guide.md#write-and-test-the-explanation) first. Return it for review before any page planning or illustration unless the request explicitly calls for end-to-end production.

Follow the [editorial principles](.github/copilot-instructions.md). Start with the linked source. Use the note to focus the explanation and research the question independently using reliable primary sources. Show how the subject works and what that understanding helps the reader decide. For the example above, trace a real issue from the agent’s judgment to the code that applies a label. Cite your sources in the guide.

Follow the [visual guide](docs/visual-guide.md). Send the research and selected [reference artwork](design/README.md) to the illustrator.

Compose for a 1122 × 1402 px portrait canvas. With Pillow installed, export to a separate file and inspect it at reading size.

```sh
python3 scripts/export_guide_canvas.py original.png guide.png
```

Give a fresh reader just the exported image and ask, “In your own words, what’s happening here, and what would you take away from it?” After they answer, compare their main takeaway, in their own words, with the original issue question (or the original request for a guide without an issue). What question does their takeaway actually answer? If a related detail became the main lesson, revise the illustration’s emphasis and review the new export. After the unaided reply, [test application in a different situation](.github/skills/evaluation/SKILL.md). Check what the page itself taught. When both checks pass, stop revising that page. For a chapter, [check the sequence](.github/skills/curriculum-review/SKILL.md) as a whole.

## Deliver the guide

Use the existing work-order branch when one exists. Otherwise, create a guide branch from current `main`. Honor any branch specified in the request.

1. Follow the [image transfer skill](.github/skills/transfer-image-asset/SKILL.md) to commit the verified publication PNG beside the guide’s README in `guides/<guide-id>/`. Link the image from that README and include the sources used.
2. Verify that the committed image’s Git blob SHA matches the reviewed publication PNG’s Git blob SHA.
3. Open a pull request against `main` (or the requested base), or update the existing PR for the guide. Show the finished illustration and return the PR link in the same response.

