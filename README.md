# The Way We Build

*An illustrated technical publication exploring how we engineer dependable systems with probabilistic AI.*

## Why this book exists

**How do we turn machines that predict into systems that produce work we can depend on?**

We investigate the principles, practices and emerging disciplines that make this possible through primary research, engineering practice and our own experiments. Model behavior, context, harnesses, tools, state, memory, evaluation and observability are parts of the answer, not a checklist of subjects to cover.

**The golden rule: return to the intent at every step.** Before starting a stage and before handing off its output, ask how this work advances our understanding of the central question. Use the answer to make an actual decision about scope, evidence, emphasis, reuse, revision or whether to stop. If it does not advance the intent, reframe or stop. A foundational explanation can contribute understanding without a practical recommendation. Do not force novelty, a slogan, or an unrelated example. Keep the original reader question intact. Record consequential decisions in the existing work record, not a new ceremony.

## Opening chapter

[Chapter 1 · A machine that predicts](experiments/publication-intent/chapter-01/README.md) is our opening chapter and first accepted editorial baseline. The operator endorsed the intellectual direction of [its first revision](https://github.com/databiker/the-way-we-build/blob/97255c5e4917e188dbdd891469e16a8213681d8f/experiments/publication-intent/chapter-01/README.md) on December 14, 2026. Use it as an editorial reference for purpose, depth and connection to the engineering problem, not as a mandatory outline, style template or source of truth. [Read it in the storybook](https://databiker.github.io/the-way-we-build/#lesson). Earlier material remains available below.

## Reading paths

The book and exercises below are curated reading paths, not constraints on the publication's investigation.

You open GitHub Copilot. There’s a box where you can type a request. Before you do, take a look around.

There’s a model selected. There’s something called effort. You can choose where the work runs. You haven’t typed a word yet. Who made all these choices?

**[Part I · What happens when I hit Go?](curriculum/#part-i--what-happens-when-i-hit-go)**

1. [Before I type anything](lessons/chapter-01/) · Six illustrated questions, from the empty window to the first request.
2. I hit Go · Where does my request go? What else goes with it?
3. It’s doing things · Why that file? Why that search? [Read the skill and search investigation](lessons/skill-loaded/illustrated-lesson/).
4. What am I looking at? · How do I read the activity and the numbers?
5. What happens if I change something? · Keep the request. Change one choice.

[Follow the open questions](https://github.com/databiker/the-way-we-build/issues/393). You can start without having used Git or written code. If you’ve traced a surprising number back to its source, you already know how to begin.

## What’s my job now?

Start with the moment you had to step in. You knew where to find the rule the agent missed. You spotted a filter that changed the meaning of a total. You knew which check would catch it.

**What did I contribute just now, and could I build that capability into the system?**

Sometimes you can make the rule easier to find. Sometimes you can turn what you noticed into a test. Sometimes two people disagree about what should count. That decision is still theirs to make.

In this book we call you the **operator** when you decide what to delegate, how the work should happen and what evidence you’ll accept. The tools, instructions and examples you put together form your **workshop**. When you arrange for the next request to go through a repeatable process with checks and a way to stop for help, you’re building an **agent factory**.

**We are integrators.** We look for what others have built, credit them, learn why it works and try it on our own problems. This field guide is a record of what we’re discovering along the way, including the things we tried and changed our minds about.

## Later practice · reviewing a change

[**Build an engineering agent factory**](curriculum/) · [Try the ticket repair](curriculum/project/) · [Compare two 8/9 fixes](curriculum/project/review/) · [Audit the existing material](curriculum/audit.md)

In one version of the practice exercise, a proposed fix repairs two ticket forms. It applies the same cleanup to shipping labels. You know why the warehouse needs those extra spaces. How could you make that knowledge available to the next worker? How would you catch the mistake if the worker missed it anyway?

The later practice exercises follow the repair from the user’s complaint through the workshop, review and a second work order. You can start at the review desk without a computer science background.

[Start with *What is an agent factory builder?*](guides/what-is-an-agent-factory-builder/README.md), then explore [the engineer’s role](guides/what-does-the-engineer-do/README.md) and [the operator’s three decisions](guides/the-operators-field-guide/README.md), then [read the field guide](https://databiker.github.io/the-way-we-build/) from The Worker through The Work, The Workshop, and The Factory.

## Request a guide

Title the issue `[Guide idea] <question>` or `[Guide update] <question>`. Use three fields in the body.

If the idea came from your own work, use the note to capture the moment you stepped in. What did you notice, and what would you want to happen next time?

**Link** — [Meet the Workflows: Issue Triage](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows/)

**Question** — What goes into one agentic workflow?

**Note** — I’m particularly interested in where agent judgment ends and deterministic execution begins.

## Create a publication

For a foundational explainer, research investigation or experiment report, follow the [publication route](.github/skills/create-lesson/SKILL.md#publication-route). Discovery prioritizes questions, emerging evidence and meaningful corrections by the golden rule. General publications do not need curriculum targets. Use existing research, synthesis, writing, review and visual methods. The production factory is itself a source of experiments; distinguish observed results from hypotheses.

## Create a lesson

For a subject explanation, chapter or illustrated lesson, follow [the lesson workflow](.github/skills/create-lesson/SKILL.md). Start with the reader’s question and stop at the requested deliverable. [See how the context engineering chapter fits together](lessons/context-window/lesson-plan.md) · [Read the illustrated context engineering lesson](lessons/context-window/illustrated-lesson/).

Keep the reader’s question in their own words. Explain the mechanism and its inputs first. Name the discipline early, teach the engineering decisions and finish with one short example. For practical questions, start with the work itself. Then [choose the matching goal](.github/skills/create-lesson/book.md) from the [master curriculum](curriculum/map.csv). Check the [existing material](curriculum/audit.md) first. Each brief identifies what the reader inherits, builds and must demonstrate. See [the context window brief](curriculum/examples/W2.md).

Before drafting, [map the full explanation to learning goals](.github/skills/create-lesson/curriculum.md). Reserve evidence for each goal and check the text before illustrating. [Compare two drafts against the same inventory](experiments/context-engineering/lesson-02/curriculum/).

For a finished lesson, [review the evidence, technical details, writing and reading order](.github/skills/create-lesson/review.md). Ask a fresh reader to explain the idea, apply it somewhere else and reconsider when one fact changes. [See what two AI readers would check if a bot quoted an expired return policy](experiments/context-engineering/reviews/).

The [website workflow](.github/skills/storybook-site/SKILL.md) renders the reviewed lesson using Option D. The cover opens the chapter or leads straight to the lesson. All guides opens the existing catalog.

## Create a guide

Check prior coverage and the golden rule for each guide. Maintain the [curriculum audit](curriculum/audit.md) for guides serving the reading path; general publications need no target. Keep the three-field request above. Follow the [editorial principles](.github/copilot-instructions.md). Start with the linked source. Use the note to focus the explanation and research the question independently using reliable primary sources. Show how the subject works and what that understanding helps the reader decide. For the example above, trace a real issue from the agent’s judgment to the code that applies a label. Cite your sources in the guide.

Follow the [visual guide](docs/visual-guide.md). Send the research and selected [reference artwork](design/README.md) to the illustrator.

Compose for a 1122 × 1402 px portrait canvas. With Pillow installed, export to a separate file and inspect it at reading size.

```sh
python3 scripts/export_guide_canvas.py original.png guide.png
```

Give a fresh reader just the exported image and ask, “In your own words, what’s happening here, and what would you take away from it?” After they answer, compare their main takeaway, in their own words, with the original issue question (or the original request for a guide without an issue). What question does their takeaway actually answer? If a related detail became the main lesson, revise the illustration’s emphasis and review the new export. When the reader’s main takeaway answers the original question, the guide is ready without another variation.

## Deliver the guide

Use the existing work-order branch when one exists. Otherwise, create a guide branch from current `main`. Honor any branch specified in the request.

1. Follow the [image transfer skill](.github/skills/transfer-image-asset/SKILL.md) to commit the verified publication PNG beside the guide’s README in `guides/<guide-id>/`. Link the image from that README and include the sources used.
2. Verify that the committed image’s Git blob SHA matches the reviewed publication PNG’s Git blob SHA.
3. Open a pull request against `main` (or the requested base), or update the existing PR for the guide. Show the finished illustration and return the PR link in the same response.

