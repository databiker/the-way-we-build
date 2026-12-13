---
name: storybook-site
description: Turn a reviewed illustrated lesson into The Way We Build website, using Option D for the cover, chapter spread and lesson. Check design, reading and navigation before delivery.
---

# Build the storybook

[Option D](../../../site/storybook.html) is the default website template. The experimental A–D comparison is historical. Use the [site configuration](../../../site/storybook.json) to select the topic, chapter and margin artwork. Keep lesson prose, captions and diagrams in the reviewed lesson.

1. Read [Frontend Design](../frontend-design/SKILL.md) for composition and typography. Keep the midnight cloth cover, brass edges, facing workshop and chapter pages, arched lesson window, paper and serif column. The illustrations explain the text. Use [Impeccable](../impeccable/SKILL.md) in [reading mode](../impeccable/reference/mode-read.md) for hierarchy, measure and breaks. Preserve this direction across chapters.
2. From the repository root install dependencies with `python3 -m pip install -r site/requirements.txt`. Run `python3 scripts/storybook.py --out _preview` for the selected chapter or `python3 scripts/workshop_site.py --out _site` for a new full Pages directory. Both render the same template. If a checkpoint fails, return to the [lesson producer](../create-lesson/SKILL.md). If an artwork heading changed, review the mapping. Never edit generated HTML to resolve a source change.
3. Follow the [Impeccable critique](../impeccable/reference/critique.md) and [rubric](../impeccable/reference/critique-rubric.md) on the rendered site. Review the design independently of the browser and detector findings. Use a trusted matching engine when available. Report skipped checks. This review complements the lesson reader.
4. Run [the build tests and browser checks](../../../site/README.md#check-before-delivery) at 320, 390, 768 and 1440 pixel widths. Open the chapter, skip directly to the lesson, follow section links, inspect the illustration captions and tables, enlarge each diagram, zoom, dismiss with Escape and confirm focus returns. Check for broken assets, clipped focus rings and horizontal scrolling. Verify the full build's All guides link and a chapter return link. Rerender after edits.
5. Show the reading result. Keep publication separate from preview. Pages deploys the full build from main.

## Sources

- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) with its license.
- [Impeccable 4.13.8](https://github.com/pbakaus/impeccable/tree/6a5c946804d4429fbc04662917b5f1d1cd276be9/.github/skills/impeccable) includes the critique procedure. The [license](../impeccable.LICENSE) and [notices](../impeccable.NOTICE.md) accompany the unmodified skill. The optional platform engine is distributed separately.
