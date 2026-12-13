# Training and context · Brief 1

[Read the lesson](README.md) · [Original figure](01-training-and-context.png) · [Revision](01-training-and-context-revised.png) · [Brief](../visual-plan.md)

The lesson uses the revised figure (Birch). Both image-only readers distinguished a learned ability from the project rule supplied with the request. The blind critic preferred Birch at phone width. The original (Maple) shows more of the reference desk.

## Method

The illustrator received only the first brief and project design guidance with the request “Illustrate this brief using our design language.” Lu Yi’s planning method preceded image generation. The illustrator chose the booking example. The original references were the [clockwork model](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/objects/model.png) and [desk](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/objects/desk.png), in that order. The revision used the first figure as its only image reference, with the original critique as feedback.

[First prompt](prompt.txt) · [Revision prompt](revised.txt)

Two separate AI readers each received one image and the same open question about what was happening and what they took away. The critic had the brief, the original assets and the lesson. This is a qualitative test.

## Original reader

An AI is asked to continue a booking project. It learned what “at most” means during training, and the note with this request tells it that yesterday’s change set the limit at three guests per booking. So it would allow a third guest and block a fourth.

My takeaway is that the AI can apply a general skill to a new project rule. The note gives it the latest rule, so the reply doesn’t show whether it remembered yesterday’s conversation.

## Maple design critique

**Verdict — Make one mobile legibility edit.** At full size the example works well immediately after the section defines context. The clockwork brain supplies the skill of interpreting a limit. Yesterday’s three-guest rule sits entirely on the green desk. Two arrows lead to one reply, where blocking a fourth guest shows the interpretation in action. The repeated underline makes the number easy to trace.

**Visual consistency.** The cream lobes, exposed brass gears, blue flower socket, bounded green desktop and pen match the originals closely. Omitting the lamp keeps the note clear. Preserve these details and the two-source layout.

**At 390 px — Moderate issue.** The headings, arrows and reply hold up. The essential desk note shrinks to roughly 9–10 px, with “project.” alone on a line. Enlarge the paper within the green edge and use larger, upright ink-blue type. Try “Continue the booking project.” over two balanced lines, then “Yesterday’s change” and “At most 3 guests per booking.” Let the rule wrap if needed. Check the result again at 390 px.

**Suggested alt text.** Training teaches the model how to interpret a limit. This request supplies yesterday’s booking limit of three guests, so the model replies that it will allow three and block a fourth.

## Revision reader

The AI learned what “at most” means during training. The current request tells it that yesterday’s change capped bookings at three guests. It puts those together and says it’ll allow a third guest and block a fourth.

My takeaway is that the AI can pick up where the project left off because the request includes the update. That reply alone doesn’t show it remembered yesterday’s conversation.

## Comparison

## Choose Birch for inline use

At 390 px, Birch makes yesterday’s three-guest limit easy to read and trace to the matching underline in the reply. Maple’s small italic note makes the reader work to find the fact that explains why the reply blocks a fourth guest. Both keep the update on the desk, separate from the learned ability, and lead the eye to one reply.

At full size, Maple’s green felt and separate sheet match the reference desk more closely. Its divider also distinguishes the request from the update. Birch’s larger lettering is worth the loss of some desk detail at phone width.

In Birch, the smallest label is “How to interpret a limit.” Enlarge it if revising, and include the distinction in alt text.
