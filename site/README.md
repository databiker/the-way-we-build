# The reading site

The GitHub Pages [build](../.github/workflows/publish-site.yml) opens on [Option D](storybook.html). The midnight-blue cover leads to Part I, Chapter 1, [Before I type anything](../lessons/chapter-01/). The three earlier lessons remain linked as further reading. Readers can go straight to the lesson, open its section list, or follow **All guides** to the existing collection. The collection lives at `contents.html`. Individual guide URLs stay under `guides/`.

## Reading by question

Chapter 1 shows one illustrated question at a time. Use **Previous**, **Next**, the arrow keys or **Sections**. Each heading keeps its own shareable address. A longer page may still scroll. A wide screen places the illustration beside the text. On a phone it appears in reading order. Return to the cover or chapter opener during the same visit to resume. Without scripting, all the questions remain readable.

The website starts a page at each main question. For a reading with several figures, `page_breaks` lists the additional heading IDs that open a page. Each page needs one reviewed illustration and caption. Optional `page_notes` link a short reading aid to a heading ID. They appear below the caption and are separate from the tested manuscript. The build fails on a missing heading, missing caption or ambiguous break.

## Assemble Chapter 1

Before drafting, reserve the chapter test with [prompt cues](../.github/skills/create-lesson/curriculum.md#2-decide-what-would-count-as-learning) for its two follow-up questions. Keep an existing reservation unchanged during a replay. The [sequence](../lessons/chapter-01/parts.json) lists six individually reviewed readings. Run `python3 scripts/chapter_reading.py lessons/chapter-01 assemble` when they change. Give the assembled chapter and its illustrations to a new reader and record the trial in `reading.md`. Use [the independent grader](../.github/skills/create-lesson/reader-evidence.md) on the three saved answers. Run `python3 scripts/reader_review.py lessons/chapter-01 prepare`, complete `integration-diagnosis.json` and inspect it with `python3 scripts/reader_review.py lessons/chapter-01 report`. Run `python3 scripts/chapter_reading.py lessons/chapter-01 finish FINGERPRINT` with the value printed at assembly. The build verifies the individual lessons, combined text, illustration order and chapter trial.

## Build from the repository root

Use Python 3.10 or later. Choose a fresh output directory for the full build.

```sh
python3 -m pip install -r site/requirements.txt
python3 scripts/workshop_site.py --out _site
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [the cover](http://127.0.0.1:8000/), [chapter](http://127.0.0.1:8000/#chapter), [the opening](http://127.0.0.1:8000/#lesson), [the first additional reading](http://127.0.0.1:8000/worker.html#lesson), [lesson two](http://127.0.0.1:8000/lesson-2.html#lesson), [lesson three](http://127.0.0.1:8000/lesson-3.html#lesson) or [catalog](http://127.0.0.1:8000/contents.html). For the chapter alone, run `python3 scripts/storybook.py --out _preview` and serve that directory. That edition omits the catalog link.

## Prepare a lesson

1. Follow [the lesson workflow](../.github/skills/create-lesson/SKILL.md) through illustration approval, the assembled reading and [application review](../.github/skills/create-lesson/review.md). [Context engineering](../experiments/context-engineering/lesson-plan.md) is the worked example. The current [lesson two](../lessons/context-window/illustrated-lesson/) teaches engineers how to design context and verify results across work orders. [Lesson three](../lessons/skill-loaded/illustrated-lesson/) follows a skill and a search in an actual Copilot session. The earlier search experiment remains available as a reference.
2. Select the topic directory, chapter title and numeral in [storybook.json](storybook.json). Append later lessons to `following_lessons` in reading order. The optional opening takes index.html and moves the original first reading to worker.html. Subsequent lessons use `lesson-2.html`, `lesson-3.html` and so on. The optional `lookup` file adds a collapsible note after the reviewed text. Use one heading and body with web links. Set `opening_paragraphs` to the number of opening paragraphs before the workshop illustration or, with a `preview` label, the shortcut to the first diagram. Match optional decorative artwork to heading text. A renamed heading requires updating the corresponding entry. An unmapped heading receives a small divider.
3. Run the [website workflow](../.github/skills/storybook-site/SKILL.md). [The renderer](../scripts/storybook.py) checks the input files, individual illustrations, saved reading and recorded review evidence before converting the reviewed Markdown. It checks the order of the PNGs and exports WebP copies for the site. Change prose, captions and diagrams in the lesson, then repeat the affected reviews. Keep generated HTML out of Git.
4. Edit [reading order](reading-order.json) to change the existing catalog sequence. [The catalog builder](../scripts/workshop_site.py) keeps the original guide artwork and validates each local link. The [design comparison](../experiments/book-design/) is a historical snapshot.

## Check before delivery

```sh
python3 -m unittest discover -s scripts -p 'test_lesson*.py'
python3 -m unittest discover -s scripts -p test_storybook.py
cp site/check-storybook.html _site/
```

Open [the local browser checks](http://127.0.0.1:8000/check-storybook.html), [additional reading checks](http://127.0.0.1:8000/check-storybook.html?lesson=worker), [lesson two checks](http://127.0.0.1:8000/check-storybook.html?lesson=2) and [lesson three checks](http://127.0.0.1:8000/check-storybook.html?lesson=3) with the site running. They exercise the cover, chapter, lesson, section links, images, menu focus, diagram captions, fit width and zoom controls at 320, 390, 768 and 1440 px. The test page stays out of the Pages build. Try the keyboard and Escape manually. Check the opening artwork, diagrams, captions, tables, return from a citation, and a guide’s link back to its chapter. These checks complement the independent lesson reading.

The Pages workflow builds a review artifact on pull requests. A push to `main` or a manual run from `main` can publish [the public site](https://databiker.github.io/the-way-we-build/).
