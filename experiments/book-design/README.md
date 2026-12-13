# The Way We Build · Book designs

Open [the comparison](index.html) in a local checkout or serve the repository root with `python3 -m http.server` and visit `/experiments/book-design/`. Switch between A, B, C and D at the cover, chapter or lesson. Each version stands alone too. These snapshots preserve the comparison. The [Pages build](../../site/README.md) uses a separate Option D template and the reviewed lesson source.

## D · The combined edition

The comparison opens on [D](D/index.html). Go straight to the [chapter](D/index.html#chapter) or [lesson](D/index.html#lesson). D keeps A’s midnight cover, B’s facing-page chapter and C’s continuous reading column. The chapter’s workshop reappears through an arch. Smaller illustrations mark how the subject changes, from a bundle of notes to a filing cabinet and one selected passage. They move from the margins to the section headings on phones. The original lesson and three diagrams are unchanged.

D is a follow-up to the original comparison below. Its navigation and enlarged illustrations were tested at widths of 320, 390, 768 and 1440 pixels. The earlier reader and critic results apply only to A through C.

## The brief

Design The Way We Build as a beautifully illustrated digital field guide for adults learning to engineer work with AI. The entire reading experience should feel as though it exists inside the watercolor storybook world established by the supplied artwork.

Three independent designers received the same [illustrated lesson](../context-illustration-comparison/illustrated-lesson/README.md), original art, navigation requirements and viewport sizes. Each page contains a snapshot of the text. Changes to the lesson will need to be carried over. These prototypes reference the original PNGs directly, so optimize delivery before public release.

| Version | Design guidance | What to look for |
| --- | --- | --- |
| [A](A/index.html) | [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Matching arches lead from the building to the workbench. The owl opens the lesson and a contents menu supports rereading. |
| [B](B/index.html) | [Impeccable](https://github.com/pbakaus/impeccable) | Green cloth, a facing-page chapter spread and a closing owl. |
| [C](C/index.html) | Anthropic followed by an Impeccable self-critique | Compare the [first pass](C/before.html) with the [revision notes](C/notes.md). The cover leads with the painting on phones and the last question receives extra emphasis. |

Designers read the published guidance directly. No external plugin runtime was installed. C used a manual critique pass. A separate evaluator then judged the rendered versions without their names or methods.

## What readers understood

Three independent AI readers each saw one version through desktop and phone screenshots and a transcript. They did not see the brief. This is qualitative feedback, with one reading per design. It cannot establish a learning advantage or measure real-world usability.

All three would investigate an obsolete answer by separating what the application could access, what it supplied on that call and what the model used. The three-guest example and the moving flower card helped each reader explain the difference.

- A’s reader wanted to know the lesson question before clicking through two opening screens.
- B’s reader found the repeated introductions slow.
- C’s reader relied on the caption to follow the two calls on a phone.
- All three found the small tool card ambiguous. On a future art pass, try “Available tool” on call one and “Limit of three guests” on call two. Keep the current art here for comparison.

## Design decision

The independent critic ranked A first for the continuous setting and readable hierarchy, B second for its desktop chapter composition and C third for its quieter mobile reading but weaker sense of place. Start with A. Put the question on the chapter opener, move enlargement controls below the art, and give returning readers a direct route to the lesson. Consider B’s closing owl and C’s uncluttered margins.

## Verification

Chromium at 1440 × 960 and 390 × 844. Checked direct fragment loads, cover to chapter to lesson, original lesson text and image loading, viewport width, all three enlargement dialogs, Escape dismissal and return to cover. The portable review copy uses compressed artwork. The repository pages point to the originals.
