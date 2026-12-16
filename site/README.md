# The reading site

[Open the book](https://databiker.github.io/the-way-we-build/) · [Chapter 1](../book/chapters/01-a-machine-that-predicts/) · [Chapter 2](../book/chapters/02-what-the-machine-sees/) · [Chapter 3](../book/chapters/03-a-machine-that-can-act/) · [Chapter 4](../book/chapters/04-the-workshop/) · [Chapter 5](../book/chapters/05-change-one-thing/) · [Design language](../design/)

The [reader](storybook.html) builds one book with a cover and [contents](https://databiker.github.io/the-way-we-build/#contents). The first chapter keeps its original spread, opening and section links. Later chapters use numbered links. Chapter 4 opens at `#chapter-4` for the spread and `#lesson-4` for the first reading page. Its section IDs start with `chapter-4-`. The Pages menu follows the active chapter. The reader saves the last page and scroll position on this device when available.

## Build from the repository root

Use Python 3.10 or later and an empty output directory.

```sh
python3 -m pip install -r site/requirements.txt
python3 scripts/storybook.py --out _site
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [the local reader](http://127.0.0.1:8000/). The [Pages workflow](../.github/workflows/publish-site.yml) builds a review artifact on a pull request. Only a push or manual run on main can deploy. Keep generated files out of Git.

## Edit the opening chapter

- [README.md](../book/chapters/01-a-machine-that-predicts/README.md) contains the text, sources and image references.
- The [workshop diagrams](../design/README.md#workshop-diagrams) have editable sources for [generation](../book/chapters/01-a-machine-that-predicts/generation.svg), [probability](../book/chapters/01-a-machine-that-predicts/probability.svg) and [the system](../book/chapters/01-a-machine-that-predicts/system.svg). Open them from a checkout with Inkscape and Liberation Serif installed so the links to shared artwork and chapter scenes resolve. To check a revision, run `inkscape book/chapters/01-a-machine-that-predicts/generation.svg --export-width=2805 --export-filename=/tmp/generation.png` from the repository root, substituting the diagram name in both paths. Compare the export with the approved chapter PNG before replacing it. The Pages build reads the approved PNG directly.
- [page-design.json](../book/chapters/01-a-machine-that-predicts/page-design.json) maps each heading ID to a distinct [chapter scene](../book/chapters/01-a-machine-that-predicts/scenes/), alt text and a takeaway. Keep the original PNG in the chapter. The build checks its SHA-256 digest and the chapter’s Markdown digest, then exports an uncropped WebP for the reader. Review the artwork and wording in context before updating either digest.
- The [talking owl](../design/README.md#the-talking-owl) closes each page. Put his words in the page’s `takeaway` field. The build exports [one shared illustration](../design/characters/owl-speaking.png) and keeps each line selectable. Check that the bubble clears the wing and the text fits at both phone and desktop widths.
- For a draft run `python3 scripts/storybook.py --preview --out _preview`. The preview is visibly marked and skips acceptance. It still checks the page design. Serve it locally using the command above with `_preview`.
- Follow the [review procedure](../.github/skills/create-publication/review.md). The [acceptance record](../book/chapters/01-a-machine-that-predicts/acceptance.json) binds the chapter, three diagrams, workshop image, baseline review and focused reviews of [pages 3 and 5](../book/chapters/01-a-machine-that-predicts/reviews/token-diagrams.md) and [page 6](../book/chapters/01-a-machine-that-predicts/reviews/system-diagram.md) to their exact bytes. A changed file requires review before updating its entry. The [production record](../book/chapters/01-a-machine-that-predicts/record.md) describes the scope of those checks.

## Edit the second chapter

- [Chapter 2](../book/chapters/02-what-the-machine-sees/README.md) uses the same [page design format](../book/chapters/02-what-the-machine-sees/page-design.json). Use the plain Markdown heading ID here. The builder adds the chapter prefix to section links.
- The three diagrams show [two calls](../book/chapters/02-what-the-machine-sees/two-calls.svg), [the omitted passage](../book/chapters/02-what-the-machine-sees/missing-middle.svg) and [timing](../book/chapters/02-what-the-machine-sees/timing.svg). Export them like the first chapter’s figures. Give each diagram in the book a distinct filename.
- The [second acceptance record](../book/chapters/02-what-the-machine-sees/acceptance.json) covers the text, replay, diagram masters and PNGs, header scenes, page design, workshop and reviews. Check the [production record](../book/chapters/02-what-the-machine-sees/record.md) before revising these.

## Edit the third chapter

- [Chapter 3](../book/chapters/03-a-machine-that-can-act/README.md) has nine entries in its [page design](../book/chapters/03-a-machine-that-can-act/page-design.json), including the sources. Link back to Chapter 2 with `../02-what-the-machine-sees/README.md`. The reader opens that chapter at `#lesson-2`.
- Pages 3, 4 and 6 show [the file request](../book/chapters/03-a-machine-that-can-act/file-request.svg), [the agent loop](../book/chapters/03-a-machine-that-can-act/agent-loop.svg) and [the next move](../book/chapters/03-a-machine-that-can-act/next-move.svg). Export each diagram as described above.
- Follow the [production record](../book/chapters/03-a-machine-that-can-act/record.md) to repeat the experiment. The [acceptance record](../book/chapters/03-a-machine-that-can-act/acceptance.json) covers the same inputs as Chapter 2 and binds the [saved output](../book/chapters/03-a-machine-that-can-act/results.txt) alongside the [replay](../book/chapters/03-a-machine-that-can-act/replay.py).

## Edit the fourth chapter

- [The workshop](../book/chapters/04-the-workshop/README.md) has [nine illustrated pages](../book/chapters/04-the-workshop/page-design.json). Pages 3, 5 and 8 show [the round trip](../book/chapters/04-the-workshop/workshop-trip.svg), [two folders](../book/chapters/04-the-workshop/two-folders.svg) and [the quotation check](../book/chapters/04-the-workshop/quote-check.svg). Use the same Inkscape export as Chapter 1.
- The [replay](../book/chapters/04-the-workshop/replay.py) requires the standard `head` command. The tests compare its output with [results.txt](../book/chapters/04-the-workshop/results.txt). Review changes to the root and Chapter 3 headings against this experiment before updating the [acceptance record](../book/chapters/04-the-workshop/acceptance.json).

## Edit the fifth chapter

[Change one thing](../book/chapters/05-change-one-thing/README.md) opens at `#lesson-5`. See its [production record](../book/chapters/05-change-one-thing/record.md) for the passage selection experiment, temporary write and artwork. Pages 3, 6 and 7 contain the diagrams.

## Check before delivery

Run the tests, then copy the browser checker into a **local** build only.

```sh
python3 -m unittest discover -s scripts
cp site/check-storybook.html _site/
```

With the local server running, open [the browser checks](http://127.0.0.1:8000/check-storybook.html). They exercise all 47 pages in five chapters at 320, 390, 768 and 1440 px, including artwork, takeaways, page controls, chapter transitions, menu, focus, resume, illustration zoom and diagram zoom. Also try arrow keys, Escape and reloading a section link. Check for clipped focus rings, missing captions or horizontal scrolling. Check the missing-page link under the `/the-way-we-build/` Pages prefix.
