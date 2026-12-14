Method: dual-agent (A: weblook · B: webdetector)

# Reading Chapter 1 on the site

[Read the chapter](README.md) · [Reader results](reading.md) · [Build and browser checks](../../site/README.md)

Two independent reviews used the generated opening page. One followed the chapter, its artwork and the source for the controls. The other ran the detector and checked navigation, assets and scripts separately. Neither had a working browser executable and display. These are source and image checks. The live viewport, keyboard, focus, resume and zoom trials remain open.

## Design review before corrections

**33/40 · Good.** The empty composer, clockwork model and recurring Operator place the diagrams in the same world as the workshop. The missing letter gives the reader something precise to find. A second visit should make the practical checks easy to reach.

| Heuristic | Score | Evidence or risk |
| --- | --- | --- |
| Status | 3 | The diagram width control mixed a pressed state with a changing action label. |
| Familiar language | 4 | Folder names and the missing letter convey the decision. |
| Control | 3 | Leaving via Cover did not preserve the latest position. |
| Consistency | 3 | The first follow-up skipped a heading level. The cover used a different name for the chapter. |
| Error prevention | 3 | A stale bookmark could return a reader to an older position. |
| Recognition | 3 | The last diagram explains the solution and the checklist was hard to find on return. |
| Efficiency | 3 | The six entries needed shortcuts to the practical reference. |
| Visual focus | 4 | Readers follow one report question with six distinct illustrated jobs. |
| Recovery | 4 | A failed diagram has a retry action and a text description. |
| Help | 3 | The control note sat below the whole chapter. |

## Findings and changes

- The reviewers both found the heading jump. The opening follow-up now uses a level-two heading. The menu keeps the six main questions in order, with a separate pair of shortcuts to **Before you hit Go** and the control note. The second link opens that note.
- The diagram width button now names its action without a conflicting pressed state. The cover uses the same chapter wording and stores the reading position when someone leaves via either exit.
- The final picture deliberately shows a worked decision. For a first-time reader, the cost is that the answer appears before the closing paragraph. The separate test changes the folder and asks the reader to decide without that hint. Keep the tested order for this edition. Watch whether a human reader catches the problem independently.

## Verification

The detector first reported three warnings and an advisory. Rechecking the rebuilt page removed the heading warning. Two warnings and one advisory remain for the edge-to-edge workshop scene, its inset shadow and the paper texture. The scene has its own text column with padding. Keep the three intentional design choices pending live checks at 320, 390, 768 and 1440 pixels.

The final site build, seven storybook tests, six chapter consistency tests, ten curriculum tests and 23 lesson tests passed. The two inline scripts passed syntax checks. The opening page has 24 unique IDs and nine images, including the six reviewed plates. All local links passed the build tests. The [browser exercise](../../site/check-storybook.html) now includes both shortcuts and returning from the cover.

## Next reader observation

Can someone using just the keyboard find the approval check, open the reference and return to the right sentence after visiting the cover?
