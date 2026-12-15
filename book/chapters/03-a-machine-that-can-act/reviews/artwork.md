# Chapter 3 · Illustration and diagram review

**ACCEPT** for the illustrated pages in [the revised chapter](https://github.com/databiker/the-way-we-build/tree/e64712d36b68860535b00815d004f925c6873f8a/book/chapters/03-a-machine-that-can-act). The scenes show relationships to look for. The diagrams supply the program names, quantities and choices. Separate AI readers saw the pictures alone before a design reviewer checked the full pages. These checks do not establish human comprehension.

## Scenes alone

The first reader saw the nine numbered pictures at 860 pixels without the chapter.

*What do you see happening in each image? In one or two sentences per picture, identify the most important relationship, and mention anything genuinely unclear.*

> 1. A robot holds a card showing a flower-marked folder at the mouth of a brass tube. A matching folder sits in a distant cabinet, though I can’t tell whether the robot is sending or receiving the card.
> 2. The robot is copying the star-shaped screw-in knob from a book onto a separate sheet. It’s chosen the star over the round knob on the facing page.
> 3. A machine with a flower-folder card in its slot has pulled open a drawer containing a matching green folder. The card seems to tell the machine which drawer to open.
> 4. The robot is drawing a large telescope from a smaller picture it’s holding beside a delivery tube.
> 5. A man is examining a crescent-moon pendant under a magnifying glass. An otherwise similar sun pendant lies beside it, though I can’t tell what he’s checking for.
> 6. Two carts carry identical sealed letters on separate tracks. A mechanical wheel controls the left track switch, while the robot operates the right one by hand.
> 7. An owl peers at an unlit lantern bearing a red check-mark seal. The other lantern is burning brightly, so I’m puzzled about what the check mark certifies.
> 8. The robot shows a drawing of the large ornate key locked inside a glass case. The man holds a much smaller, simpler key and seems to be wondering whether it opens the case.
> 9. A red cord physically links a picture of a flower-marked folder to the matching folder in an open drawer. I can’t tell what the brass cylinder midway along the cord does.

“Off goes the ticket” sets the direction on page 1. On page 5 the contrasting symbols registered even though the reader called the watches pendants. The owl asks where to aim the magnifier. The question about certification belongs on page 7. On page 9 the owl names the capsule and asks what came back.

## Diagrams alone

A different reader saw numbered copies at 720 and 342 pixels without chapter text or captions.

*What is each diagram telling you? Follow the paths, give your takeaway from each, and say what if anything is unclear or easy to misread at either size. Reply in your own words, under 240 words.*

> 1. The model asks for `cat input.md`. The harness checks the request, and the local shell runs `cat`, which opens the file. The command succeeds and returns 10,674 characters. The harness omits 674 before the next model call. The dashed line pairs request and reply. A matching ID alone doesn’t prove success. At 342 px, `elided_chars` is small, and I had to look twice to see that 674 was the amount removed.
>
> 2. One user request can trigger several model calls. The harness checks limits before each call. A tool request leads to execution or denial, then the request and outcome enter the history and the loop returns to the limit check. Reaching a limit or accepting a final answer ends the run. Either way, someone still needs to check the work. At 342 px, the qualification under “Answer” is easy to miss. Neither size shows where an answer judged nonfinal goes.
>
> 3. Both paths request the whole file, receive an omission warning, then use the same permitted command to read lines 67–80. The difference is who picks the range, a preset rule or the model. The parallel rows make that clear at both sizes. “Whole file” briefly suggested the entire file was visible, until I read “Text omitted.”

The middle diagram is one possible loop. We kept the adjacent discussion of a system that can generate another call after a formatting error. The text carries the key quantities for small screens. The reader retains full zoom detail for tall figures.

## Independent design review and retest

The reviewer checked the passages, page metadata, all nine scene PNGs at 720 pixels, the SVG masters and their exports at 342 and 720 pixels, with further narrow views and enlargements. The comparison used the original workshop, robot, inspecting and thinking Operator, speaking owl, model, apron, notes, passage, gear, cabinet and desk alongside the Chapter 1 system diagram. All nine full pages were checked in Chromium captures at 390 and 1440 pixels. The reviewer separately checked the revised pages 1, 3 and 5 at both sizes.

- **Character and setting.** The Worker’s enamel, brass and flower, the Operator’s cap, glasses and hoodie, the wood and green desk, and the directional light match the original workshop. Dusk on pages 4 and 7 brings out the sketch and glowing lantern.
- **Mechanism.** The ticket, the gripper on the pull and the folder make three distinct parts visible. The technical figure keeps the identifier link separate from the path of execution. The return pipe feeds the limit check. Both exits precede evaluation. The side-by-side choices on page 6 retain permission checks in both paths. The pictured model path remains hypothetical.
- **Layout.** The first heading originally stranded “A” alongside the chapter number. The folio now carries the number and the title fits in two balanced lines on the phone and one on desktop. Tables and code fit. The longest owl line on page 4 clears the wing at both widths. The revised text on pages 3 and 5 preserves the reading order and spacing.
- **Limits.** The distant flower on page 1 is small. Page 6 shows matching payloads more clearly than the destination outside the frame. At 282 pixels the smallest labels approach 10 pixels. Readers may need zoom. The reviewer found no reversed branch, clipped text or hidden owl line.

## Original files and transfer

Built-in ImageGen produced nine opaque PNGs using the reference order below. The original paths are relative to the production workspace. The illustrators copied the original bytes and recorded byte counts and unfiltered Git object IDs. The committed [image checkpoint](https://github.com/databiker/the-way-we-build/tree/0025b7749f2afdf4d8d587ac510bb6a89f4c73c9/book/chapters/03-a-machine-that-can-act/scenes) preserved those objects. Recovery used the recorded originals and newly fetched GitHub bytes. The temporary generation directory was no longer available for another comparison.

| Page | Source | Bytes | Git blob |
| --- | --- | --- | --- |
| [1](../scenes/01-the-request.png) | `generated_images/exec-89962e95-4f09-439a-8d11-c99e195b0da0.png` | 3568539 | `4c0990159b852cf542fb9d0d01a7284c546dc128` |
| [2](../scenes/02-the-catalogue.png) | `generated_images/exec-ebe97ffd-afb5-45b7-b987-e950b472df8d.png` | 3516833 | `6b943a5f896f47861474272987605c5786aaa1dd` |
| [3](../scenes/03-the-drawer.png) | `generated_images/exec-6516eb01-3318-40c4-921e-dae77be51489.png` | 3500655 | `9218a365869475d5d965ae1362d90cc2ac078cbd` |
| [4](../scenes/04-the-return.png) | `generated_images/exec-f27d1687-7da4-4553-ba79-928cd5a52d75.png` | 3482393 | `2b8fd862594c338d7d871ff8ea7e59f4954abe38` |
| [5](../scenes/05-the-second-look.png) | `generated_images/exec-3862350d-e91c-40f1-a17b-9e6009357a3b.png` | 3667205 | `29eb664d425edc1c35a9c7b3de20308d412c5b7a` |
| [6](../scenes/06-the-switch.png) | `generated_images/exec-a7072983-6a76-40bb-8e04-0ec25b315820.png` | 3681147 | `2d7c61e6524634af4d8890585976b23cdbcde9ab` |
| [7](../scenes/07-the-seal.png) | `generated_images/exec-3b8eaac4-5d6c-4a3f-a5f3-2a590c76bb85.png` | 3392327 | `6f872543ef993a26e496780a724b268ebc7f26b5` |
| [8](../scenes/08-the-stop.png) | `generated_images/exec-830c06a7-ace5-4de7-8cfa-034cecc1798f.png` | 3427833 | `ab642730cf9e00775683f1643e6e6dd9c8a75c96` |
| [9](../scenes/09-follow-the-thread.png) | `generated_images/exec-b01b5123-ba96-4f0e-9b7d-569d888f29cb.png` | 3801992 | `a294195c626a0ae3b6a93a59ac1e7a62704a3ec0` |

An independent audit at `640b9202109390c56f3afb99169cc7b0dc6cba7f` checked all twelve PNG blob IDs and SHA-256 digests. The nine scene digests match [page design](../page-design.json). The three SVGs contain 30 links to seven verified design originals. The diagram maker reproduced each 2,805-pixel PNG byte for byte with Inkscape 1.4 and Liberation Serif. The audit checked files and references separately from that export test.

| Diagram | PNG bytes | PNG Git blob |
| --- | --- | --- |
| [file-request.png](../file-request.png) · [SVG](../file-request.svg) | 3051701 | `f2c09d252511dfa7ea37f493b967048f1030b96a` |
| [agent-loop.png](../agent-loop.png) · [SVG](../agent-loop.svg) | 2620036 | `a6740f8f47a75650f7eec14f533472e9fc03ff19` |
| [next-move.png](../next-move.png) · [SVG](../next-move.svg) | 3053694 | `2a34b62591b9f71453edc07fec95d4f83a9fd570` |

## Final illustration prompts

Each entry gives the ordered reference files and the recorded prompt as a JSON string. The generation setting was `transparent_background=false`. These records were recovered from the two illustrators. The chapter PNGs are the originals for future builds.

<details>
<summary>Page 1 · 01-the-request.png</summary>

1. [08-one-passage](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/01-a-machine-that-predicts/scenes/08-one-passage.png)
2. [robot](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/robot.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)
4. [cabinet](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/cabinet.png)

```json
"Use case: illustration-story. Paint one entirely new full-bleed chapter scene in the illustrated book of the supplied original references. A very wide 2.35:1 panorama, approximately 1920 × 818 pixels; exactly match the aspect ratio of Image 1. This is a single continuous edge-to-edge landscape illustration, no frame or margins. The reference images are for style and identity only.\nImage 1 sets this book's wide proportions, ink line, color, lighting and receding sunlit archive. Image 2 is the exact Worker character, retain cream enamel head, navy crown, brass eyes, coil antenna, flower earpiece and brown leather apron over navy. Image 3 supplies the green desk. Image 4 supplies the real oak filing cabinet with its single tilted brown owl, ivy and forest-green tabbed folder bearing an eight-petal gold flower.\nStory question, never letter it: How did a machine that predicts the next token get a file opened? Make it clear that a request travels while the real folder stays far beyond reach. Compose a fresh establishing panorama looking diagonally from one close desk down a long sunlit workshop. On the left a waist-up delighted Worker at the green desk leans in, brass fingers sliding one small ivory ticket just into the dark, flared round mouth of a brass pneumatic dispatch tube near center. Keep the face of this ticket toward us and its design large and legible: only a simple blue-ink outline of a tabbed file folder with a gold flower centered on it. A real brass tube leads away toward the archive. Across a generous stretch of floor and strong shafts of light, on the far right see the actual matching green folder nestled among other files in its cabinet beneath the owl. Make the gap between the two places luminous with morning sunlight through mullioned windows, cool blue mountains, amber wood and a trail of shadows. The paper drawing, the physical tube and the distant source must all be distinct. There is no loose document at the desk and no human hand.\nFinish like the actual book art: refined dark sepia pen contours, finely hatched details, jewel-like translucent watercolor glazes over lightly textured paper, lively white highlights on brass, luminous light and rich local colour. Give the central teaching detail bold silhouettes and room to read even in a small header. No typography of any kind, no handwriting or imitated text strokes, no letters, numerals, labels, arrows, diagrams, speech balloons, signs, watermarks, panels, dividers, borders, humans or extra characters. Do not reproduce the reference layouts."
```

</details>

<details>
<summary>Page 2 · 02-the-catalogue.png</summary>

1. [07-the-right-view](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/07-the-right-view.png)
2. [robot](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/robot.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)

```json
"Use case: illustration-story. Paint one entirely new full-bleed chapter scene in the illustrated book of the supplied original references. A very wide 2.35:1 panorama, approximately 1920 × 818 pixels; exactly match the aspect ratio of Image 1. This is a single continuous edge-to-edge landscape illustration, no frame or margins. The reference images are for style and identity only.\nImage 1 sets this book's wide proportions and rich print finish and shows the quality of illustrations drawn on parchment. Do not repeat its maps. Image 2 defines the Worker's exact mechanical brass fingers, cream enamel cuff and navy details. Image 3 defines the green leather desk and blue-and-gold fountain pen.\nStory question, never letter it: How can a prediction ask for a tool? Of two items in a catalogue, only one is being copied onto the outgoing request. Create an intimate oblique close-up looking down at a sunlit green workbench. The open illustrated catalogue dominates the left side; two distinct large and unambiguous blue ink product portraits only, one per page. The left leaf depicts ONE circle-shaped brass cabinet pull knob with its short threaded stem; the right leaf depicts ONE unmistakable five-point STAR-shaped cabinet pull knob with its short threaded stem. Across a strip of green felt, on the right a separate smaller ivory request card shows a faithful hand-drawn copy of only that five-point star knob, also in blue ink. The Worker's articulated brass hand enters from the right edge, holding one navy pen with gold nib touching the very last line of this star-shaped knob on that separate card. Keep both copies of the star readable, one on the book and one on the card. Make the cue visual and spare with generous clean vellum around each picture. No face needed. Real hand tools, a hammer, screwdriver and dividers, hang untouched on the shaded wooden wall rack in a narrow background strip. Bright honey light across deckled book pages, rich deep green reflected in the polished metal and a navy cloth binding. No maps or bridges.\nFinish like the actual book art: refined dark sepia pen contours, finely hatched details, jewel-like translucent watercolor glazes over lightly textured paper, lively white highlights on brass, luminous light and rich local colour. Give the central teaching detail bold silhouettes and room to read even in a small header. No typography of any kind, no handwriting or imitated text strokes, no letters, numerals, labels, arrows, diagrams, speech balloons, signs, watermarks, panels, dividers, borders, humans or extra characters. Do not reproduce the reference layouts."
```

</details>

<details>
<summary>Page 3 · 03-the-drawer.png</summary>

1. [11-the-original](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/11-the-original.png)
2. [cabinet](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/cabinet.png)

```json
"Use case: illustration-story. Paint one entirely new full-bleed chapter scene in the illustrated book of the supplied original references. A very wide 2.35:1 panorama, approximately 1920 × 818 pixels; exactly match the aspect ratio of Image 1. This is a single continuous edge-to-edge landscape illustration, no frame or margins. The reference images are for style and identity only.\nImage 1 sets this book's wide proportions, brilliant ink and watercolor finish, craftsmanship in metal, paper, lamp glow and oak. Discard the watch and the book. Image 2 is the exact original cabinet, ivy, flower folder, and single warm brown curious owl to preserve in close-up.\nStory question, never letter it: What actually opens the file? Show a physical machine gripping a drawer and pulling it out after receiving a small ticket. A single dramatic three-quarter mechanical close-up, almost at drawer height. On the left: an ivory request ticket half inserted upright in a slot in the brass drive mechanism. Clearly visible on the ticket is only a simple blue-ink drawing of a tabbed file folder bearing a gold eight-petal flower. From the very same mechanism an articulated linkage with a few brass pivots stretches across the picture. Show its two curved blunt gripper fingers unmistakably CLAMPED AROUND the shiny brass pull of one oak drawer, fingers curling behind the pull. Emphasize that solid contact in the center of the picture. The linkage is physically pulling the drawer outward from the cabinet at right toward the left foreground. Show the long exposed wooden side sliding out, a shadowed cavity behind, cream paper files inside and the recognizable dark teal green folder with its golden flower facing us. No other drawer open. Above, the original brown owl leans over the cabinet looking down at the action, head tilted. Golden light catches the pivots, oak grain and exposed folder in contrast with cool blue afternoon shadows in a timber workshop. No Worker, human, hand, book, clock, watch, ribbon or instruction drawing.\nFinish like the actual book art: refined dark sepia pen contours, finely hatched details, jewel-like translucent watercolor glazes over lightly textured paper, lively white highlights on brass, luminous light and rich local colour. Give the central teaching detail bold silhouettes and room to read even in a small header. No typography of any kind, no handwriting or imitated text strokes, no letters, numerals, labels, arrows, diagrams, speech balloons, signs, watermarks, panels, dividers, borders, humans or extra characters. Do not reproduce the reference layouts."
```

</details>

<details>
<summary>Page 4 · 04-the-return.png</summary>

1. [08-a-late-arrival](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/08-a-late-arrival.png)
2. [robot](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/robot.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)
4. [passage](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/passage.png)

```json
"Use case: illustration-story. Paint one entirely new full-bleed chapter scene in the illustrated book of the supplied original references. A very wide 2.35:1 panorama, approximately 1920 × 818 pixels; exactly match the aspect ratio of Image 1. This is a single continuous edge-to-edge landscape illustration, no frame or margins. The reference images are for style and identity only.\nImage 1 sets this book's wide proportions, illustration style, saturated dusk lighting and expressive surprise. Omit the press, the lantern picture, the human, and the exposed brain. Image 2 is the exact Worker character, intact closed cream enamel head, navy crown, brass eyes, coil antenna, flower earpiece and brown leather apron over navy. Image 3 is the green desk and navy fountain pen. Image 4 is for the textured parchment and green corner with gold flower only, omit ALL writing.\nStory question, never letter it: How many times did we ask? The last reply supplies the clue for the next inquiry. Create a fresh close three-quarter view across the green worktop toward a single amazed Worker in the center, eyes wide and mouth a little open in delight, leaning over two distinct pictures of the same telescope. On the left, underneath a brass delivery tube, the Worker's one brass hand holds an open cylindrical brass mail capsule with hinged cap. A partially unrolled curved cream reply page sticks out, clearly showing a small, simple blue ink picture of an old-fashioned long telescope on a tripod. Keep the picture visible. On the right, on an entirely separate clean sheet flat on the green desk, the Worker's other hand is already drawing a much larger blue-ink copy of that same telescope on a tripod with the navy pen, nib touching the lines. Make the little returned image and the new large image unmistakably related. At the far right a second brass dispatch tube waits empty, secondary to the drawings. A deep blue early-evening window with the first stars and the warm pools of lamplight glinting on curved metal set the mood. Two hands only. No actual telescope.\nFinish like the actual book art: refined dark sepia pen contours, finely hatched details, jewel-like translucent watercolor glazes over lightly textured paper, lively white highlights on brass, luminous light and rich local colour. Give the central teaching detail bold silhouettes and room to read even in a small header. No typography of any kind, no handwriting or imitated text strokes, no letters, numerals, labels, arrows, diagrams, speech balloons, signs, watermarks, panels, dividers, borders, humans or extra characters. Do not reproduce the reference layouts."
```

</details>

<details>
<summary>Page 5 · 05-the-second-look.png</summary>

1. [04-the-missing-middle](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/04-the-missing-middle.png)
2. [operator-inspecting](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/operator-inspecting.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)

```json
"Use case: illustration-story. Commission a NEW, full-bleed panoramic illustration in this exact picture-book series, using the supplied images as references. Match the FIRST image’s exceptionally wide landscape aspect ratio 2.35:1, approximately 1920 × 818. One continuous natural scene filling all four edges. Match its minute sepia ink contours, little engraved hatch marks, luminous layered watercolor washes on textured paper, rich jewel colors, alternating light and shadow, brass glints, inviting atmosphere and fine craftsmanship. Let the important shapes read instantly even at the width of a phone.\nImage 1 supplies the finished style, the workshop and the torn paper motif, image 2 the exact Operator and magnifying glass, image 3 the green desktop only.\nShow the moment the Operator notices that two nearly identical recovered scraps bear DIFFERENT pocket watch faces. A tight, slightly high three-quarter view of the green workbench. At the left edge the Operator in his brown hoodie bends close, signature gold flower on navy cap, bare temples, large amber glasses, blond mustache and short darker beard. He peers intently through his brass magnifier at a cream scrap on the desk. Compose the round lens over the drawing, clearly enlarging the dark blue face of a gold pocket watch with a single enormous GOLD CRESCENT MOON on it. Just beside it, outside the lens and fully visible, is a second separate scrap of the same size with the SAME pocket watch drawing, except its blue face has a round golden SUN with pointed rays. Both watch faces toward the viewer, two big clear contrasting symbols, no other watches. Above the two loose scraps, a single long blank cream paper strip lies horizontally on the felt, torn into two ends with a scrap-sized space of green between the jagged edges, echoing image 1. A curling paper reel at one side. No cutting machine. Keep the two distinct watches and torn edges in the light. A sliver of ivy and a warm sunlit timber windowsill in the background. Only this one person.\nNo words, letters, numerals, handwriting, labels, captions, arrows, diagrams, panels, borders, watermarks or empty margins. No collage or cutouts."
```

</details>

<details>
<summary>Page 6 · 06-the-switch.png</summary>

1. [03-the-envelope](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/03-the-envelope.png)
2. [robot](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/robot.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)

```json
"Use case: illustration-story. Commission a NEW, full-bleed panoramic illustration in this exact picture-book series, using the supplied images as references. Match the FIRST image’s exceptionally wide landscape aspect ratio 2.35:1, approximately 1920 × 818. One continuous natural scene filling all four edges. Match its minute sepia ink contours, little engraved hatch marks, luminous layered watercolor washes on textured paper, rich jewel colors, alternating light and shadow, brass glints, inviting atmosphere and fine craftsmanship. Let the important shapes read instantly even at the width of a phone.\nImage 1 is the exact reference for the sunlit timber workshop, quality of rendering and navy-and-brass mail design, image 2 is the exact Worker character with cream enamel arms, jointed brass hands, blue cap and flower insignia, image 3 the green bench surface. Omit the giant envelope, art supplies and lamp.\nShow what moves each of two little tabletop railway switches. A dynamic low oblique close-up from just above rail height, facing two matching miniature mail railways side by side, on ONE continuous green workbench. Two little blue open mail carts trimmed in gold, each carrying one small cream envelope, wait on their respective tracks a little farther back, wheels sitting on rails. Each pair of brass rails branches like a Y toward the viewer. The two switch controls dominate the foreground. At left a large pear-shaped eccentric brass cam on a fixed axle presses a short brass connecting rod against the left moving rail, all exposed and easy to trace. At right the Worker's small jointed brass hand firmly grasps the round navy knob on a little upright brass lever linked directly to the right moving rail. Each switch has only one controller. The right lever and the left automatic cam are equally prominent, widely separated, unobscured. Worker leans in thoughtfully from upper right, face and cream arm visible, attention on its own lever. A narrow glimpse of the sunny workshop window and ivy at back. No human, no owl. Avoid extraneous machinery or track crossings.\nNo words, letters, numerals, handwriting, labels, captions, arrows, diagrams, panels, borders, watermarks or empty margins. No collage or cutouts."
```

</details>

<details>
<summary>Page 7 · 07-the-seal.png</summary>

1. [06-checking-the-lantern](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/01-a-machine-that-predicts/scenes/06-checking-the-lantern.png)
2. [owl-shelf-curious](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/owl-shelf-curious.png)
3. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)

```json
"Use case: illustration-story. Commission a NEW, full-bleed panoramic illustration in this exact picture-book series, using the supplied images as references. Match the FIRST image’s exceptionally wide landscape aspect ratio 2.35:1, approximately 1920 × 818. One continuous natural scene filling all four edges. Match its minute sepia ink contours, little engraved hatch marks, luminous layered watercolor washes on textured paper, rich jewel colors, alternating light and shadow, brass glints, inviting atmosphere and fine craftsmanship. Let the important shapes read instantly even at the width of a phone.\nImage 1 supplies the EXACT brass and navy glass lantern design and picture-book finish. Omit the robot, inspection apparatus, paper and signs. Image 2 supplies ONLY the curious brown owl with amber eyes, cream face and dear tilted head. Image 3 supplies the green workbench. \nA quiet intimate evening close-up at eye level. Show in a single glance how the lantern with the approval seal stays dark while its unmarked twin actually shines. EXACTLY TWO lanterns, full view from their brass bases up to their ring handles, identical in size, silhouette and construction to the little pear-shaped lantern in image 1, standing on the same green bench with space between. At left the owl perched directly on the worktop bends its head inquisitively, beak almost touching the DARK lantern in the middle. That central lantern has a dark navy glass globe with NO light or flame inside. A large vivid scarlet wax seal embossed with a single raised check mark hangs on a short red ribbon from its ring handle, clearly silhouetted just to one side of that dark globe. At right, the second lantern has a bare brass ring handle, NO ribbon, NO seal, and a brilliant white-gold flame in its glowing glass belly that casts a warm pool of golden light across the desk. The red seal belongs ONLY to the unlit lantern. In the near background the workshop's ivy-trimmed arched wooden window looks out on pines and blue mountains in indigo twilight, with softly painted navy books on the far edge. No extra lamps, humans, robots or other animals. Give the seal, unlit glass and bright flame equal clarity.\nNo words, letters, numerals, handwriting, labels, captions, arrows, diagrams, panels, borders, watermarks or empty margins. No collage or cutouts."
```

</details>

<details>
<summary>Page 8 · 08-the-stop.png</summary>

1. [07-the-load-test](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/01-a-machine-that-predicts/scenes/07-the-load-test.png)
2. [robot](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/robot.png)
3. [operator-thinking](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/characters/operator-thinking.png)
4. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)

```json
"Use case: illustration-story. Commission a NEW, full-bleed panoramic illustration in this exact picture-book series, using the supplied images as references. Match the FIRST image’s exceptionally wide landscape aspect ratio 2.35:1, approximately 1920 × 818. One continuous natural scene filling all four edges. Match its minute sepia ink contours, little engraved hatch marks, luminous layered watercolor washes on textured paper, rich jewel colors, alternating light and shadow, brass glints, inviting atmosphere and fine craftsmanship. Let the important shapes read instantly even at the width of a phone.\nImage 1 supplies the finished style, light, and timber workshop only. Do not include its bridge, weights, magnifier or tools. Image 2 gives the exact Worker, image 3 the exact thoughtful Operator, and image 4 the green bench.\nPaint a compelling face-to-face moment when the Worker requests something only the Operator can unlock. Warm side light, eye-level medium close-up across one green bench. At LEFT the friendly cream enamel robot Worker, navy head plate, brass eyes and gold flower, empty leather apron pockets, holds out ONE cream request card in its brass fingers. The card faces us and shows just a big simple blue ink drawing of an old-fashioned long key with a distinctive three-lobed bow. In the center on the bench a closed glazed oak display case with a prominent brass lock and black keyhole contains the real matching LARGE GOLDEN three-lobed key, displayed upright against dark blue velvet, clearly visible behind the glass with fine reflections. At RIGHT the Operator wears his navy flower cap, large amber glasses and brown hoodie, bare temples, blond mustache and short darker beard. He considers the request with a raised eyebrow. He alone holds a much SMALLER brass key by its simple round loop, between finger and thumb, near the lock but still distinctly separated from it by open air. Keep both keys and the drawing clearly visible and separate. The case remains shut. Robot touches only the card. Human holds only the small key. No other keys, no owl. Background with quiet leafy window light and a few books.\nNo words, letters, numerals, handwriting, labels, captions, arrows, diagrams, panels, borders, watermarks or empty margins. No collage or cutouts."
```

</details>

<details>
<summary>Page 9 · 09-follow-the-thread.png</summary>

1. [11-the-original](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/book/chapters/02-what-the-machine-sees/scenes/11-the-original.png)
2. [desk](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/desk.png)
3. [cabinet](https://github.com/databiker/the-way-we-build/blob/554445b722c7b845435ebbfaffe46299d7624ba9/design/objects/cabinet.png)

```json
"Use case: illustration-story. Commission a NEW, full-bleed panoramic illustration in this exact picture-book series, using the supplied images as references. Match the FIRST image’s exceptionally wide landscape aspect ratio 2.35:1, approximately 1920 × 818. One continuous natural scene filling all four edges. Match its minute sepia ink contours, little engraved hatch marks, luminous layered watercolor washes on textured paper, rich jewel colors, alternating light and shadow, brass glints, inviting atmosphere and fine craftsmanship. Let the important shapes read instantly even at the width of a phone.\nImage 1 supplies the exact night lighting, colors, polished finish and file drawer. Omit the watch, ribbon and book. Image 2 supplies the green desk and its brass corners. Image 3 supplies ONLY the open oak filing drawer and its deep teal-green file folder with a single gold flower. Omit the owl.\nPaint an overhead close-up of a late-night still life where a reader's eye can follow a continuous deep red thread from a little drawing through a message capsule to the actual file. The broad green leather desktop fills the composition, lit by warm lamplight falling diagonally across it, midnight blue shadows and a few ivy leaves just at the upper edge. At far left a small wooden spool of thick crimson thread rests beside a single large deckle-edged cream card, slightly askew. On the card a simple blue-ink drawing of one tabbed file folder with a gold flower centered on it. A single vivid red strand from the spool passes through a punched eyelet in the card's right corner and arcs across an uncluttered stretch of green. In the middle it loops once through the round eye of a small cylindrical brass message capsule with navy end caps and continues toward the right. Its end is tied to a brass clip on the tab of the matching real deep teal-green folder bearing exactly the same large gold flower, at the front of a pulled-open oak filing drawer among a few plain cream folders. Show the drawer at a high enough angle to see into it and still see the gold flower. One red strand, easily traced, no tangles, no other red objects. Make the card, capsule and actual folder ample and unmistakable. No characters, animals, hands, clocks, book or diagrams.\nNo words, letters, numerals, handwriting, labels, captions, arrows, diagrams, panels, borders, watermarks or empty margins. No collage or cutouts."
```

</details>
