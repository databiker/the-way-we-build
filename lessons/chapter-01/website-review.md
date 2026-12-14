# Eight illustrated pages

[Read the chapter](README.md) · [Reader results](reading.md) · [Browser exercise](../../site/check-storybook.html) · [Earlier review](https://github.com/databiker/the-way-we-build/blob/a53776e28e0f4952536661adbc626bc4d1a9381e/lessons/chapter-01/website-review.md)

## Reading path

What is a model? Why are there so many? How do I choose? The opening reading has three page turns. Each of the five subsequent readings has one page. An illustration appears alongside the words when space permits and in reading order on a narrow screen. One question can still scroll. The menu jumps directly to a question, checklist or control note. The existing anchors remain available.

## Independent design and behavior checks

The first reviewer rated the initial paginated version 31/40. The second reviewer exercised the script in a simulated document and ran the design detector. Two warnings and an advisory concerned the existing workshop scene, inset shadow and paper pattern. We kept those elements of the book. The short-screen sticky artwork, unclear last turn, missing keyboard help and resume position needed attention.

We bounded sticky artwork by height. The last page leads to controls at the top and labels the next chapter as an opening question on GitHub at the bottom. The menu explains keyboard navigation. Arrows leave selections, menus and dialogs alone. A return through the cover preserves the page and reading position. The two margin notes answer questions from the reader trial. One links the task guidance to the comparison table. The other explains the return to the app. The final design review identified the margin note as a possible focus target on resume and we added it.

The eight-page simulation covered all 12 menu links, 14 adjacent links, the keyboard, focus after Back, and Resume. All 36 local targets resolved. We also checked the generated script syntax and decoded the eight exported illustrations. These checks leave actual browser dimensions, zoom, focus and keyboard behavior for a live walkthrough. A Chromium launcher was present without its executable.

## Reproduction

The [build procedure](../../site/README.md) validated the site and 31 guides. All 49 tests for the active reading site, lesson workflow, curriculum and chapter passed. Broader discovery still reports one failure and three errors. The same results recur with the earlier revision's scripts and README. The legacy assembly tests reference a composition in the retired book directory. The earlier site builder expects a “Read the book” heading. Neither is used by the active Pages workflow.
