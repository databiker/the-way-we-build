# Who engineers the factory?

![Three human stewards pass a checked example to the engineer at a shared bench. Agents run work orders. The return tray carries a failed check back to the people who can improve the workflow.](factory/preview.jpg)

This standalone concept proof explores collaborating responsibilities. Data, semantic and application stewards maintain quality in their domains. They supply standards, examples and evaluations. Agentic systems engineering uses that knowledge to design the shared environment and repeatable workflows. Agents execute the work. A failed example gives the people at the bench something concrete to change and test. The labels describe work people can share across job titles.

[See the fresh one-sentence run, its picture-only reading and the revision.](intent-only/README.md)

## What happens when the same method draws a relationship?

![The orders and customers copies each have an On success arrow into Match. Their separate files contain customer ID 1027, which the notebook uses to find Ava.](relationship/preview.jpg)

The existing [06.28 guide and research](../../../../book/02-the-work/06-pipelines-and-orchestration/05-when-can-activities-run-in-parallel/) supply the example. The connectors describe when the notebook starts. Its code joins records from separate files. The [accepted layout on #247](https://github.com/databiker/the-way-we-build/pull/247) provides the comparison for #240.

## Source and rebuild

Each folder holds the original transparent PNG, the editable teaching layer in diagram.svg, the page copy in composition.json and the 836-pixel preview. Both runs used the hybrid route on main revision `0041aeebeede54f968ec176608a246d9f3296ceb`. Each generation invocation received the actual files listed below from design/references/.

| Reference | Git blob | Use |
| --- | --- | --- |
| reasoning-effort-slide.webp | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` | Ink, faces, warm parchment and page identity |
| data-lake-slide.webp | `00731137b50f0be68e1a4383d9bcbe93923b9c49` | One continuous scene with a visible mechanism |
| parquet-slide.png | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` | Readable records and illustrated objects |

The factory brief called for one shared bench, a checked example passed to the engineer, agents using the same jig and a return tray for failed work. The relationship brief called for one continuous records counter holding a crate, a ledger and a notebook. Both left page furniture, labels and precise connections to assembly. Each proof embeds its original teaching PNG once. Both reuse the default owl and scroll and the refined background from [#241](https://github.com/databiker/the-way-we-build/pull/241), blob `8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532`.

To reproduce both previews, start in a **disposable checkout** of this proof. The background substitution below is local to the render. Use the existing assembler, Inkscape, ImageMagick and Liberation Serif. The SVG export adjustments provide Inkscape with the embedded image links and the installed copy of the kit typeface.

```sh
git fetch origin refs/pull/241/head
git show cc5802a7788ffa17ff582a443189fb0126574284:design/storybook/background-refined.png > design/storybook/background.png
p=design/storybook/proofs/factory-regression
for n in factory relationship; do
python3 scripts/assemble_guide.py "$p/$n/composition.json" --out "/tmp/243-$n.svg"
sed -i 's/<svg xmlns=/<svg xmlns:xlink="http:\/\/www.w3.org\/1999\/xlink" xmlns=/;s/ href=/ xlink:href=/g;s/Storybook, serif/Storybook, Liberation Serif, serif/g' "/tmp/243-$n.svg"
inkscape "/tmp/243-$n.svg" --export-filename="/tmp/243-$n.png" 2>/tmp/243-ink.log
convert "/tmp/243-$n.png" -resize 836x -sampling-factor 4:4:4 -quality 94 "$p/$n/preview.jpg"
done
```
