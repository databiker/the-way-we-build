---
name: storybook-site
description: Build and check the illustrated book for GitHub Pages. Use for page design, navigation, chapter previews and verified releases.
---

# Build the reader

Use the [shared template](../../../site/storybook.html) and [design language](../../../design/). Keep the midnight cover, brass edges, facing workshop and chapter pages, paper and serif column. Every reading page uses one heading, illustrated header, explanation, any technical figures, a short line from the [talking owl](../../../design/README.md#the-talking-owl), and page controls. Decide what each illustration explains before choosing its assets.

1. Edit prose, diagrams and page metadata in the chapter. Never patch generated HTML. Follow the [publication workflow](../create-publication/SKILL.md) for changes to the explanation or evidence. Write the takeaway as dialogue in `page-design.json`. Check it against the passage and leave the speech bubble to the reader template.
2. Follow the [build and preview instructions](../../../site/README.md). A failed acceptance check must be resolved on the reviewed inputs. Only the verified build goes to Pages.
3. Inspect the result on a phone and a large screen. Check reading order, line length, spacing and page transitions. For a visual critique use the pinned [reading criteria](https://github.com/pbakaus/impeccable/blob/6a5c946804d4429fbc04662917b5f1d1cd276be9/.github/skills/impeccable/reference/mode-read.md) and [design rubric](https://github.com/pbakaus/impeccable/blob/6a5c946804d4429fbc04662917b5f1d1cd276be9/.github/skills/impeccable/reference/critique-rubric.md) as needed.
4. Run the [browser checks](../../../site/README.md#check-before-delivery). Distinguish browser results from independent design review and reader comprehension. Show the result, report limitations and keep the PR unmerged until authorized.
