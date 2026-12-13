# What does a language model know right now?

[Read the reviewed lesson](../context-illustration-comparison/illustrated-lesson/) · [Build the website](../../site/README.md) · [See the chapter plan](lesson-plan.md)

Option D places this first context engineering lesson in **The Worker**. The midnight cover opens to the workshop and the lesson question. The continuous page follows one change to a booking rule through three illustrated examples. The closing table asks what the system could access, what the model received and what it used.

## What the reviews changed

A design reviewer inspected the initial desktop and phone layouts independently of a second reviewer who tested the browser and ran a source scan. The first design pass rated the experience 30/40, with seven minor findings and one polish item. The score describes the first build. No second design score was assigned.

| Observation | Revision |
| --- | --- |
| Following the paper citation and going back lost the reading position. | Preserve the vertical position in browser history and remember the article link. |
| The initial fitted view of a portrait diagram could be smaller than the inline image. | Label that action “View full diagram” and keep zoom separate. |
| Zooming in could crop the text of interest. | Zoom about the selected point and show a panning hint. Keyboard users get a scrollable region. |
| A returning reader had to scroll through six sections to find a passage. | Add a compact section list with direct links, current section emphasis and Escape dismissal. |
| The repeated workshop scene delayed the example. | Show the outdated requirements problem before the arched workshop window. |
| The cover description assumed the same crop on every screen. | Reframe toward the workbench on phones and describe the shared scene. |
| A failed diagram could disappear without an explanation. | Offer the descriptive text and a retry action. |
| The chapter briefly scrolled sideways during the turn. | Clip the animated spread at the page boundary. |

## Verification

The browser check passed at 320 × 700, 390 × 844, 768 × 1024 and 1440 × 960. It exercised the cover, chapter, lesson, section anchors and three diagram controls at each size. Manual checks covered keyboard zoom, Fit, Escape, focus return, the section list and navigation to the existing catalog. After the fix, returning from the citation restored the same 6,378 px position in the desktop test.

A source scan flagged the edge-to-edge chapter image, the inset frame shadow and the cloth texture. The text has its own inset and the remaining effects are deliberate parts of the cover. The browser did not support a live detector overlay. The checks used the source scan and rendered pages.

The [original reader response](https://github.com/databiker/the-way-we-build/blob/a52e7114055657172fdd53b20bc6b79e68ebda09/experiments/context-illustration-comparison/illustrated-lesson/lesson-reader.md) is about the assembled lesson. The browser and design checks evaluate its presentation. They provide no new evidence about comprehension or the planned transfer question. The [later reader trials](reviews/) covered a revised first lesson. Lessons two through four remain in the plan.
