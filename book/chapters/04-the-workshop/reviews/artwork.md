# Chapter 4 · Reading the pictures

A separate model reviewer first saw the nine scenes numbered at 790 px with no passages or descriptive filenames. The first version of page 8 used a press. We replaced it before assembling the [illustrated draft](https://github.com/databiker/the-way-we-build/tree/b0d513703df88a2317e761c7098f165d0511d723/book/chapters/04-the-workshop).

*What do you see happening in each? In one sentence per image identify the most important relationship and say if anything is unclear.*

> 1. The robot looks puzzled as it compares a mountain card with a sailboat card, though it’s unclear what it’s trying to decide.
> 2. The robot’s apron lies beside a mechanical brain hovering over a matching socket, but it’s unclear how the apron and brain work together.
> 3. A long brass tube connects a message capsule on the desk to a distant workshop housing the brain, suggesting a way to send it messages.
> 4. The robot holds a picture of a key beside a padlocked drawer, leaving me wondering whether the picture can unlock it.
> 5. The mountain and sailboat cards are filed in separate drawers, and an owl peers down at the sailboat.
> 6. The robot pulls a mountain card from an envelope with a broken seal while the drawer behind it stays locked.
> 7. A man appears to be replacing the cream-colored brain with a green one, though it’s unclear how the green brain’s pins fit the base.
> 8. The man operates a press to make what looks like a copy of the mountain picture in the green folder.
> 9. An owl holds a red ribbon linking a loose sailboat painting to a matching picture in an open book, though it’s unclear whether the ribbon is a bookmark or shows how the pictures are connected.

## A second look

**REVISE.** The press suggested making a copy. We drew a comparison instead. The socket illustrates a swap, without claiming compatibility based on the pins.

*What do you see in the replacement? For each figure follow the route, including where each branch ends. Anything ambiguous? Up to 135 words total.*

> **Scene 8.** A man compares two mountain landscapes through a magnifying glass. Only the left picture contains a red sailboat.
>
> **Figure 1.** The CLI sends a question to Azure AI Foundry. The model requests a README read, the CLI checks permission and reads locally, then sends the result back. The model replies to the terminal. The final return is described but has no arrow.
>
> **Figure 2.** The command branches by working directory. The project root returns “The Way We Build” and Chapter 3 returns “Chapter 3 · A machine that can act.” Using the full root path makes both return “The Way We Build.”
>
> **Figure 3.** A successful read, correct file and matching words lead to Verified. Every No joins the right-hand route to Unverified. The branches are clear.

## Reading size

We added a final arrow back to the local terminal and clarified that the CLI sends descriptions of tools.

*Now compare the final nine scenes and three diagrams with the passages at reading size. Check them against the design guide and the relevant original design art, including workshop.png, robot.png and the model. Can the reader follow the important actions, arrows and stops? Check for ambiguity, clipping and implied claims, and give a scoped ACCEPT, REVISE or BLOCKED with the material limitations in 150 words.*

> **ACCEPT for visual comprehension.** I checked all nine pages at 390 pixels and pages 3, 5, 8 and 9 at 1440 pixels against the passages, design guide and original artwork. The Worker, apron, clockwork brain, Operator, cabinet and owl remain recognizable. The key drawing, unopened drawer and envelope support the distinction between permission and supplied information. The replacement scene 8 makes the missing sailboat easy to spot.
>
> Figure 1 now follows the local read through the remote model and back to the terminal. Figure 2 clearly separates both working directories and their shared full-path result. Figure 3 sends every No to Unverified and three Yes answers to Verified. No clipping observed.
>
> The passages explain what the model swap and ribbon cannot establish alone. Small diagram text is readable but benefits from enlargement. This review covers static screenshots, without testing interactive zoom or independently verifying product behavior.

*Please check the revised reading page 8 at 390 and 1440 px only. Does the revised writing remain clear with the same illustration and diagram? Up to 55 words with a visual verdict.*

> **ACCEPT.** At both widths, the numbered reads clarify why identical headings can receive different verdicts. The diagram makes the failed source check easy to follow. The missing sailboat illustrates comparison more broadly, and the owl brings readers back to it. No clipping or overlap observed.

## Original art and transfer

All reference paintings were available from [revision 7e61a13](https://github.com/databiker/the-way-we-build/tree/7e61a136dad369d6884774f349de34742f605ab7). Each row lists the originals sent with the page brief. “Scene” is the [opening picture from Chapter 3](../../03-a-machine-that-can-act/scenes/01-the-request.png), used for scale, light and the perspective of a wide chapter heading.

[Workshop](../../../../design/places/workshop.png) · [Worker](../../../../design/characters/robot.png) · [Apron](../../../../design/objects/apron.png) · [Brain](../../../../design/objects/model.png) · [Operator](../../../../design/characters/operator-inspecting.png) · [Cabinet](../../../../design/objects/cabinet.png)

| Page | Images supplied | Follow this detail |
| --- | --- | --- |
| 1 | Workshop, Worker, Scene | The same flower on two different pictures |
| 2 | Workshop, Apron, Brain, Scene | One part can be swapped while the other stays |
| 3 | Workshop, Scene, Brain | The message crosses the valley |
| 4 | Worker, Workshop, Scene | A picture of a key beside the lock |
| 5 | Workshop, Cabinet, Scene | Each picture comes from a different drawer |
| 6 | Worker, Workshop, Scene | The mountain arrives in an envelope |
| 7 | Operator, Brain, Workshop, Apron | A second brain, the same rack of tools |
| 8 | Workshop, Operator, Scene | Only one copy has the sailboat |
| 9 | Cabinet, Workshop, Scene | The ribbon leads to the source |

Each file under `scenes/` is an unaltered generated original. The original paths below are relative to the generation workspace. The original bytes, the [committed scenes](https://github.com/databiker/the-way-we-build/tree/ac37b4aa7f309834830ea4ae779cb44c726f3171/book/chapters/04-the-workshop/scenes) and the GitHub blobs agree. The site derives WebP copies during its build.

| Page | Original path | Bytes | Git blob |
| --- | --- | ---: | --- |
| 1 | `generated_images/exec-23dd6c3a-f842-477b-b367-c6a4d0a85644.png` | 3579963 | `d9c58d829ec4d1fa72e2828649a670baf73dfdbd` |
| 2 | `generated_images/exec-1f100e29-f4ba-4acd-ad79-7d52a149dec2.png` | 3473474 | `0ee5b21460925d1ac14aea5e1684341231f007cc` |
| 3 | `generated_images/exec-07d50374-25a6-45de-9abf-ea84f2f1dad9.png` | 3846634 | `495e4ded44efde45d416eafcf43218f56482a6f8` |
| 4 | `generated_images/exec-5c4c450a-1dca-47dc-9a18-c108bea9fd24.png` | 3349849 | `8200e0fc714d0ce44f7097c7ab1c9ab287d9e4d0` |
| 5 | `generated_images/exec-1febc21b-75a6-48a5-9e5d-b38585817463.png` | 3294296 | `9e9c98001387c7099ac2854c2faa98e6735c9259` |
| 6 | `generated_images/exec-fcb5acdf-f0c0-45b0-9a0d-640e01b367cd.png` | 3499366 | `87605c1c6d1c03705489ae2b6cf8c76d23c5ca54` |
| 7 | `generated_images/exec-d4530655-ef17-4772-805b-b02877c9f780.png` | 3631834 | `b5a97a0a9c053e10134952cae7a4f4ba2b706148` |
| 8 | `generated_images/exec-df14eb16-0743-4b20-9bf5-57ce701c188a.png` | 3670681 | `1c86c57305e3f2d644756e305d05c5ff58593ce2` |
| 9 | `generated_images/exec-0b4d0d35-7594-4207-ae12-ecc9c83acaec.png` | 3595111 | `4fe7fad1251ba06a42d4f3114fb6e49d30741757` |

We drew the diagrams in SVG using the existing workshop bezels, type and pipe details. [Inkscape export instructions](../../../../site/README.md#edit-the-fourth-chapter) apply to all three transparent PNGs at 2,805 px wide. Their geometry, labels and arrows are editable. No shared painting changed.
