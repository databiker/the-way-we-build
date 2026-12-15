# Chapter 2 · Illustration and diagram review

The eleven wide scenes invite the reader to spot a difference. The three diagrams name what moved, when it moved and what survived. The watch on a scrap of paper returns in the complete ledger, then disappears from the enlarged desk. The illustration is an analogy. The formatter replay is the evidence.

## Originals

All reference files came from [the same book revision](https://github.com/databiker/the-way-we-build/tree/0cc66a57c11e5a6f62ce93c10df8b27040090a97). The table lists the image inputs in order. The first is a [Chapter 1 scene](../../01-a-machine-that-predicts/scenes/). Other names identify individual [characters](../../../../design/characters/) or [objects](../../../../design/objects/). Every name takes the .png extension. These are the originals sent to the illustrator. No photo inputs were used.

| Page | Chapter 1 reference | Additional originals |
| --- | --- | --- |
| 1 | 08-one-passage | robot, desk, cabinet |
| 2 | 04-a-bridge-on-paper | operator-thinking |
| 3 | 02-two-ways-to-make-a-flower | robot, notes, passage |
| 4 | 02-two-ways-to-make-a-flower | passage |
| 5 | 06-checking-the-lantern | operator-inspecting |
| 6 | 08-one-passage | desk, robot |
| 7 | 04-a-bridge-on-paper | desk |
| 8 | 06-checking-the-lantern | robot, passage |
| 9 | 09-back-to-the-source | notes, passage |
| 10 | 07-the-load-test | operator-inspecting, robot |
| 11 | 09-back-to-the-source | cabinet, passage |

Each source PNG was compared byte for byte against the copy stored under scenes. The following paths are relative to the production workspace. The IDs come from git hash-object --no-filters. The site exports a separate WebP copy at build time.

| Page | Original | Bytes | Git blob |
| --- | --- | ---: | --- |
| [1](../scenes/01-the-reading-desk.png) | `generated_images/exec-197002b1-2397-4757-9ffb-2844a5c977aa.png` | 3,674,084 | `b31f4dd4b23efe5b24948270c45909bbaab3d76e` |
| [2](../scenes/02-the-difference.png) | `generated_images/exec-9ae3c1bf-f874-4b70-bfd3-762a852fdce4.png` | 3,601,550 | `fdfefdeda10238c3bfeb4f4a814244792930e65f` |
| [3](../scenes/03-the-envelope.png) | `generated_images/exec-486157bd-1489-4624-bdd6-8ba4dc1ee7f8.png` | 3,845,572 | `81534b2085e99af285737f90dca5e8a0ee217852` |
| [4](../scenes/04-the-missing-middle.png) | `generated_images/exec-1915ba19-23c7-445f-a77d-e6886c68cdb4.png` | 3,488,064 | `7c8cf033619f02b3a695f4bba20d7731a7674743` |
| [5](../scenes/05-the-record.png) | `generated_images/exec-8bf0402d-7813-4b97-b0de-751e8f3b0a48.png` | 3,707,329 | `74a9f1123b3a67405a63c3d61759bee9fec39402` |
| [6](../scenes/06-more-room.png) | `generated_images/exec-67d61d52-f4bd-4c46-a103-9e39ce06b426.png` | 3,524,265 | `9cea6e032f18920e0095c6d9686388acf4aa9c9d` |
| [7](../scenes/07-the-right-view.png) | `generated_images/exec-d9c50d21-f5bf-4d23-b5c1-300daaa4da46.png` | 3,773,067 | `e11391fa8a52fdf0c3d70cbc13151e473b451dae` |
| [8](../scenes/08-a-late-arrival.png) | `generated_images/exec-d919984d-ed44-4603-ad82-ed4892d7f498.png` | 3,747,751 | `f5ef748172e9bb347f25a513a258ab9bc5ecdda1` |
| [9](../scenes/09-the-handoff.png) | `generated_images/exec-9b8ffe1f-5a35-4f7d-80be-862a02e45960.png` | 3,782,482 | `01caff8c4f251e42e0d7d5db12aabd6a5aa30540` |
| [10](../scenes/10-the-comparison.png) | `generated_images/exec-7c882f73-6399-40f5-af96-f6bc0cf901c4.png` | 3,622,049 | `2415c3d06ae40013103c6d4f78cf95e6796739ec` |
| [11](../scenes/11-the-original.png) | `generated_images/exec-598b54f9-9a2d-4d28-ab3c-8eff046a6142.png` | 3,898,102 | `62d66622e0d6830aeff6d754279e725d26e99462` |

<details>
<summary>Illustration prompts</summary>

Each generation used the following shared opening, the numbered direction and the shared ending. All eleven used opaque backgrounds.

> Create ONE brand-new ULTRAWIDE landscape storybook panorama 2.35:1 ratio, sized like the first reference. It is a wordless full-bleed header illustration in the very same illustrated book as the first reference. Match its exquisite traditional ink outlines, visible watercolor pigment and crosshatching on textured paper, midnight blue, burnished golden brass, warm chestnut wood, teal-green felt and cream palette exactly, detailed, joyful and luminous. Carefully match the provided original character and prop sheets where mentioned. The first reference is for palette, painting style and panoramic proportion ONLY. Paint this different scene:

1. A single SINGLE-POINT perspective composition looking from behind the little robot over its blue cap and shoulder on the lower right. Its gaze lands on just ONE small ivory sheet with a dark teal folded corner bearing a gold flower, in a pool of golden lamplight at center on the emerald desk. On the sheet is a tiny blue ink drawing of a pocket watch. In front of the desk, a spectacular receding curved wall of hundreds of wooden card catalogue drawers rises into shadow. One drawer is open and contains matching teal folders. Surprise of scale — one page in reach versus an enormous archive all around. Warm glowing hanging lamp. No human.

2. A close overhead view with two almost identical cream instruction cards next to each other flat on green felt. Both show the same hand-drawn beautiful blue-and-brass lantern. The important difference: on the card on LEFT beside the lantern is a VERY CLEAR golden sun with rays, whereas on the card on RIGHT beside the lantern is a navy crescent moon with a single star. The brass magnifying lens held from the bottom edge by one brown-sleeved human hand is over the moon. Only these two large drawings, no writing, no other pictures. Close crop, no faces, warm side lighting on the deckled paper, the green felt continues into a sliver of old wood with the corner of a blue book behind. The reader should immediately notice the one fact that changes the answer.

3. A lively eye-level close-up: the little cream enamel robot worker in a russet leather apron on the left at his emerald green desk carefully packs ONE large open dark-blue and gold dispatch envelope. From the open envelope at center, three visually distinct materials fan out very clearly: a folded sketch of a brass clock, a small ivory slip bearing the gold flower seal, and a blue instruction card with a pale drawing of a wrench. One articulated brass hand supports the pouch and the other slips in the flower page. A bundle of old notes fastened with russet string stays outside the packet, lying on desk at right. Morning light, navy manuals and ivy. Emphasize the different sources that travel together, no humans or owl.

4. An exquisitely detailed close-up of a brass paper cutting contraption in this workshop, NO people or faces. A long ivory illustrated paper strip runs horizontally from a wooden spool on the left through two small gold rollers on the right. A glaring central gap of several inches in the strip reveals the green desktop between the two torn ends. Directly below the gap lies the detached missing paper scrap bearing a very clear vivid blue pocket watch. The strip ends have subtle lines of decorative cursive texture and no other watches. A brass blade hangs over the gap. Make it instantly clear that the precious detail was cut from the middle. A single wider horizontal scene.

5. The bespectacled Operator from the reference, precisely the same navy flower baseball cap, bald bare temples, light sandy mustache and very short beard, dark brown hoodie, on left leaning in and holding a magnifying glass with curiosity. Close on an emerald desk where he compares an open bound ledger with a loose shorter copy, side-by-side. The original ledger has a conspicuous small blue ink pocket watch between two rows of ornamental script strokes. Beside it the loose copy has the two rows but an empty gap where the watch should be. The magnifier is over the original watch. No actual words or digits. The key idea is that the record kept what the copy lost. No robot or owl.

6. High three-quarter perspective, the tiny cream and brass robot worker at far left has slid out a HUGE new extension of polished green felt desktop, nearly all of it empty, with visible wooden rails and a bright brass hinge joining it to the old green desk. On the original surface before the worker lie the two torn halves of a single cream page separated by an obvious missing strip exposing the green felt. The worker peers down at that puzzling gap, one hand to its chin. The desk and large empty new surface dominate the frame. Warm light crosses the empty green. The point is that extra room alone did not bring back the missing piece. No human.

7. Still life looking down at three ways of seeing the same tiny arched wooden footbridge across a blue river. Use three adjacent separate pieces of parchment on a green felt workbench with a brass ruler, NO real bridge outdoors. Left, a tiny torn scrap showing a few planks. Center, a large beautiful clear blue and ochre watercolor plan showing the complete graceful arched wooden footbridge with BOTH banks of the river. Right, a very large curling, intricate valley map with mountains, roads, trees and winding blue river where the same bridge is TINY and hard to find. Three clear scales. The middle is the most immediately useful to see the bridge. No faces, words or labels.

8. A dramatic almost side-on moment at a green workshop bench. Left foreground a beautifully detailed brass hand printing press is raised above a finished dark BLUE ink print of a lantern on a cream work card. The little robot worker in the center has just finished printing, one hand still on the press handle, and turns in surprise towards the RIGHT where a single brown sleeved human hand has only just arrived with a new drawing of a bright RED lantern on a fresh page. Exactly two lantern images, BLUE finished, RED new instruction. The red sheet is too late to affect the print already made. No other visible persons. Workshop window at dusk.

9. Close, intimate still life for a handoff at dusk. Show a full open work journal with many workshop sketches at left, and a much smaller cream note with a conspicuously EMPTY, gold-outlined square check box beside a tiny blue drawing of a pocket watch at the center. A short golden ribbon ties this small note back to the corresponding watch sketch on the big journal. On the right a brass approval stamp rests ON ITS SIDE, unused, with its engraved face lifted away. The square on the note is clearly empty. One small amber lamp, distant blue dusk, dark green felt desk. No lettering or faces, no checkmark; the uncertainty must survive compression.

10. The bespectacled Operator at left in his navy flower cap, sandy light mustache and brown hoodie, and the cream and brass robot worker at right, side by side studying two parallel rows of small brass lantern prototypes on the green worktable between them. Each row has four lanterns, some brightly glowing with yellow light and some distinctly unlit dark cobalt blue. In upper row more lamps dark, lower row nearly all lit. The Operator holds a pencil over a little ruled tally sheet. Robot points to ONE dark lantern amongst the bright ones. Evening mountain window. Show careful comparison of many outcomes, no text or graphs. The desk and the small lamps fill the bottom half; close, human, warm.

11. A final quiet night-time still life looking obliquely along the workshop desk at a large open blue-bound illustrated reference book. The left page has an intricate authentic blue and brass exploded drawing of a brass pocket watch; the real open watch with luminous gold gears rests on the right page. A narrow teal ribbon from the page leads up toward a single open wooden card-catalogue drawer with a matching teal folder marked with a gold flower. Stars and dark mountains through a small leaded-glass workshop window, warm honey pools of light from a brass lamp. No characters, no owl, the source and the object can be compared at a glance.

> No words, lettering, numerals, captions, type, title, bubbles, borders or white margins. Edge-to-edge rectangular painting, clear uncluttered silhouettes, no collage, no text overlays. Match the intricate painterly reference rather than a 3D render. Wide 2.35:1 horizontal crop.

</details>

## Editable diagrams

The [two calls](../two-calls.svg), [omission](../missing-middle.svg) and [timing](../timing.svg) drawings use the brass and enamel treatments from [the first chapter](../../01-a-machine-that-predicts/system.svg), plus the original gear, clockwork brain, apron, notes and passage where shown. Their PNGs were exported from the SVGs at 2,805 pixels wide with Inkscape and Liberation Serif. The reader exports them at 2,400 pixels wide for zooming. The center gap is proportional to 674 of 10,674 characters. The letters identify the two versions, without implying that every character in the gap changed.

## Image-only reading

A separate model reader saw the eleven scenes in order without text or the chapter question. Asked what the images alone conveyed and what remained unclear, the reader reported the following.

1. A robot faces a vast archive with a pocket-watch sketch on its desk. Its task is unclear.
2. Someone compares the same lantern by day and night, scrutinizing the moon and star.
3. The robot presents a portfolio of designs and an award. What the award recognizes is unclear.
4. A machine cuts a paper strip beside a watch illustration. The purpose of the cut is unclear.
5. A man closely examines a watch illustration beside a blank sheet.
6. The robot studies two short notes at a vast, mostly empty desk. The empty space’s meaning is unclear.
7. The robot draws a river valley beside a detailed bridge picture. Their precise relationship is unclear.
8. The robot looks surprised by a red lantern drawing while printing a blue version.
9. A detailed watch diagram accompanies a small watch card with an empty box. What belongs there is unclear.
10. The man and robot compare eight lanterns, some glowing and others dark, and record observations.
11. An open watch reveals its gears beside a diagram showing how its parts fit together.

> What does each diagram tell you, and what is unclear?

- **Two calls** — The model requests a file. The application reads it and decides how much text reaches the model on the second call. The selection criteria are unspecified.
- **Missing middle** — Cutting 674 characters makes two different briefs appear identical. Reading the relevant section alone preserves each version’s instruction. “Both instructions survive” could imply they appear together.
- **Timing** — An early rule can guide drafting and review. A late rule can guide only review of the existing draft. Whether review can trigger a rewrite is unclear.

We changed the two ambiguous labels, then asked the same reader to examine just the updated figures.

> What is clear or unclear now?

**Missing middle** now makes clear that cutting the middle erases the difference, while reading the section alone preserves each version’s own instruction.

**Timing** now makes clear that a late rule can guide revisions even though it couldn’t influence the first draft. Both earlier ambiguities are resolved.

## Independent visual review

A fresh reviewer compared the assembled chapter and all fourteen figures to the design originals and Chapter 1 at reading size. The reviewer checked alt text, owl lines, diagram labels, arrows, omissions and implied claims. The first pass flagged the star beside the moon and the scope of the identical results in the diagram alt text. We narrowed the question to the lanterns alone and named the formatter. We also addressed the envelope in the [reader retest](reader.md).

> Recheck the wording now in README.md, page-design.json and the assembled text, including the envelope illustration and revised owl lines on pages 2 and 3. Give your final publication decision on the visuals.

**ACCEPT** for visual publication after rechecking the revised chapter (`e0af181f`) and page design (`4162dba6`).

- The lantern-only question now excludes every night clue. The envelope shows selected materials and omitted notes. The owl identifies the application as the packer, and the diagram identifies what reaches call two.
- The revised alt text correctly attributes identical output to the formatter. The 5,000 + 674 + 5,000 split, restored instructions, call sequence and timing arrows agree with the text.
- All 11 scenes and three diagrams read clearly at 720 px and match the workshop originals and Chapter 1 examples. The scenes illustrate the reasoning. The two calls are reconstructed, and the formatter comparison establishes text survival only.

I checked reduced diagrams at 330 px. The local browser executable was missing, so I couldn’t verify live owl placement or zoom behavior. This was a comparison with the assembled text, separate from any blind image-only reading.

## Independent technical check

> Independently check the technical claims in the three final diagrams against README.md and replay.py. Rerun the replay with the pinned input.md and mini.yaml, and inspect actions_toolcall.py and the formatter. Check that the alt text and diagrams do not overclaim.

**ACCEPT.** All three diagrams and their alt text match the chapter. Both pinned hashes passed. The replay and direct formatter check confirmed that the 21-character edit falls entirely within the 674 omitted characters. Both full reads produced identical 10,278-byte formatted outputs. Each 1,094-character section preserved its own instruction. The raw records remained distinct.

The two-call sequence is a reconstruction. The pinned agent uses Bash. The timing diagram describes possible influence, without promising compliance. No live model or service behavior was tested. No files changed.

> Please recheck the updated missing-middle.png alt and the two owl lines on pages 2 and 3.

**ACCEPT.** The revised alt text correctly limits the byte-for-byte match to formatted text. Page 2 isolates the lanterns from the day and night clues. Page 3 correctly credits the application with assembling the second call. The page metadata matches the updated chapter hash.

This focused check used a supplied source packet. The [earlier technical check](text.md) also examined original sources independently.

## Independent editorial check

> What question does the illustrated second chapter answer, how does it serve the book, and is there a missing causal step or a distracting example? Check the two owl lines about lanterns and the envelope.

**ACCEPT.** Chapter 2 asks which facts could change the right answer, who supplies them, and how we can tell whether they helped. It takes Chapter 1’s account of prediction into engineering practice. The paired briefs show exactly how a tool can retrieve a decisive phrase and the application can omit it. The chapter then separates evidence of delivery from evidence of better work. The timing diagram explains why a corrected final answer can conceal a failed first draft.

I found no missing causal step or distracting example. The lantern question invites readers to test whether the visible evidence is enough. The envelope question directs them back to the application’s choices. Figure 4 makes the second call’s contents explicit.
