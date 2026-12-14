# Reading lesson two on the web

[Read the lesson](illustrated-lesson/) · [Reader evidence](reviews/) · [Build instructions](../../../site/README.md) · [Earlier website review](https://github.com/databiker/the-way-we-build/blob/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/website-review.md)

Two AI reviewers worked separately. One assessed the design at 1363 × 936. The other scanned both rendered pages and exercised their controls and layout in a browser. The lesson readers took their test separately, with the original PNGs and captions.

## What the design reviewer saw

The reviewer could trace the missing exception from the folder to the rankings and the final two repairs. The joined second places make the surprise in the rankings visible. In the last picture the empty slot on the first desk explains why giving the app more room would change nothing. Returning from the chapter resumed the same passage.

The biggest interruption came in the middle. A new reader had to remember how the ranks combined, then scroll past a tall drawing to find out whose desk they were looking at. In the dialog, enlarging the diagram sent the two headings in opposite directions off screen. A keyboard reader could leave the section menu open over the text and a phone user had to pan across an image at least 980 pixels wide. The reviewer rated the mental effort moderate. Seven section choices and the distance from the prediction exercise back to the opening added to it.

| Heuristic | Score out of 4 | Findings |
| --- | ---: | --- |
| Status | 3 | F3 |
| Familiar language | 3 | F2 |
| Control | 3 | F4 |
| Consistency | 3 | F2 |
| Error prevention | 4 | Reversible navigation |
| Recognition | 3 | F5, F6 |
| Efficiency | 3 | F1 |
| Visual hierarchy | 3 | F7 |
| Recovery | 3 | F8 |
| Help | 3 | F9 |
| **Total** | **31/40** | **Good** |

This is the assessment before adjustments. The previous 27/32 left two categories unscored. The two totals use different denominators. The earlier work on table row headers, caption placement, the end note and reading position remains in place.

## Changes and retest

| Finding | Priority | What changed |
| --- | --- | --- |
| F1 · Enlarging the ranking diagram lost the comparison. | P2 | Fit width keeps both labels in view. Zoom in still lets a reader inspect details. |
| F2 · The illustration uses “Rule” for the definition and the desk for the reranker. | P2 | The dialog now shows the existing caption above the drawing. The running text still explains the calculation before naming rank fusion in the illustration. |
| F3 · The current section could go stale. | P2 | While Sections is open its location marker tracks the visible heading. |
| F4 · The open menu covered the reading column on keyboard exit. | P2 | Moving focus outside closes it. Escape still returns to the Sections control. |
| F5 · The exercise relies on sentences several screens back. | P2 | The menu includes Opening so a reader can return to the quoted text. The exercise still refers back to the opening. |
| F6 · Seven links ran together. | P3 | A divider marks the shift into the exercise. |
| F7 · Readers had to scroll past a picture to discover the diagram control. | P3 | The underlined action precedes each image. The image remains clickable. |
| F8 · A repeat image failure could replace a focused control. | P2 | The retry button stays in place if another attempt fails. A status message reports the result. |
| F9 · Keyboard panning was hard to discover. | P3 | The zoom view names the arrow keys and the diagram region can receive focus. |
| F10 · Opening a lesson from the other page could leave focus on the document body in Chrome. | P2 | The page checks heading focus after a new document loads at the lesson link. |

## Browser and detector evidence

The design reviewer repeated the desktop reading at 1363 × 936. Both tall drawings now fit the width without sideways scrolling. The reviewer could see the captions and pan instructions, scroll with arrow keys, press Escape to return to the trigger, leave Sections with Tab and return to Opening. The retest caught a missing current marker at the very top. The marker now defaults to Opening before the first heading reaches the navigation bar.

The first browser pass verified chapter and footer links between both lessons, the guide catalog, heading focus within a page and Escape from Sections and the diagram. The [browser checks](../../../site/check-storybook.html) cover 320 × 700, 390 × 844, 768 × 1024 and 1440 × 960. Each lesson contains three diagrams.

The private chapter preview uses the same lesson HTML and diagram files as the Pages build. The preview’s existing guide catalog uses full-resolution WebP copies to reduce its size. The Pages build keeps the catalog PNGs.

After the change, the browser reviewer verified that both cross-page links landed on the lesson heading. Tab to Cover and Shift+Tab to The Worker closed Sections, and Escape restored focus after scrolling. Repeated network failures were reviewed in the source. A screen reader and a real network outage were outside this run.

The final browser checks passed at all four widths on both pages. They covered heading focus, the Opening location marker, keyboard exit, the three captions and the width, zoom, fit and focus controls in each lesson. The browser reported no page errors. The read-only browser precluded a live detector overlay.

The final markup scan flagged five items on lesson two and four on lesson one. The inset frame shadow, paper texture and full-width workshop scene are deliberate. The chapter text had 54.5 pixels of horizontal padding on desktop. A new dialog padding flag on each page refers to the container. The controls have their own padding. The chapter question’s 1.25 line height did not crowd the two lines on desktop. The reviewers found no blocking issue in the revised layout.
