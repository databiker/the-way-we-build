# What Does a Language Model Know Right Now?

> Create an illustrated guide titled What Does a Language Model Know Right Now? using our design language.

Each approach used a separate session with the same [written explanation](section.md), [visual guide](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/docs/visual-guide.md), [design language](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/README.md) and five reference images. Each had access to the [synthesis](https://github.com/databiker/the-way-we-build/blob/15b70549e4d751eb86b0464890fcdaa74929a0e2/experiments/knowledge-synthesis/context-engineering/README.md) and the four underlying reports from [Gemini](https://github.com/databiker/the-way-we-build/blob/86fd306a84628a9e3766ff938a67ae564dca2d22/experiments/gemini-deep-research/context-engineering/README.md), [Last30Days](https://github.com/databiker/the-way-we-build/blob/e78df60b0f45c26c240c623f17c0f2cbe70ee215/experiments/last30days/context-engineering/README.md), [DeerFlow](https://github.com/databiker/the-way-we-build/blob/328079da141c14302770e8994bec1238e510ed3f/experiments/deerflow-deep-research/context-engineering/README.md), [Research Atlas](https://github.com/databiker/the-way-we-build/blob/6f8b76c072944ba93bf4ca9e937b8b3d338ee0af/experiments/research-atlas/context-engineering/README.md).

The short prompt was identical. Each session wrote its own image generation instructions. No finished guide, new example or prescribed composition accompanied the prompt. The worked material in the writer’s section and original research was preserved.

| Approach | Original PNG | Generation instructions |
|---|---|---|
| A · Repository illustrator | [View A](A/page.png) | [Prompt A](A/prompt.txt) |
| B · Lu Yi’s planning and critique, then the repository illustrator | [View B](B/page.png) | [Prompt B](B/prompt.txt) |
| C · Baoyu Infographic in direct generation mode | [View C](C/page.png) | [Prompt C](C/prompt.txt) |

## Completed lesson batch

[Read the illustrated lesson](illustrated-lesson/) · [Fresh reader response](illustrated-lesson/lesson-reader.md) · [Run the controller](controller.md)

## Single-brief experiment

[See the first inline figure](illustrated-lesson/01-training-and-context-revised.png) · [Compare both versions and read the reviews](illustrated-lesson/review.md)

## Review method

Each fresh AI reader received just one image and the same question. The design critic received all three images under neutral names, the written section and original design references. Readers and critic had no access to each other's responses. One generation and one reader per condition make this an exploratory comparison.

## Original assets

- [design/characters/owl-shelf.png](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/characters/owl-shelf.png) · `ce145c6bc5a71554fcac10a8e72b4c584917dc21`
- [design/characters/robot.png](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/characters/robot.png) · `0a70246394227266704ba6df2ff80f22487e103b`
- [design/objects/desk.png](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/objects/desk.png) · `bfe8d5ffd16ce830b258e5513afcdbedad5248ca`
- [design/objects/model.png](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/objects/model.png) · `575f6bb6bd6ef66c361bd286a317e3b1cbf913e5`
- [design/places/workshop.png](https://github.com/databiker/the-way-we-build/blob/866a8b8a35a40e64bd96d982eb8b2bb685879f57/design/places/workshop.png) · `2caa47d90fe9489eea643eecac13297b51af123c`

## Skill provenance

- [infographic-design](https://github.com/leoluyi/skills/tree/23789c8042404450f47fedd1c1e0b9403af01eb1/skills/infographic-design) · 25 files · Git tree `c1841814475b4ea3b800e16c6811c3cd32a779ec`
- [baoyu-infographic](https://github.com/JimLiu/baoyu-skills/tree/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-infographic) · 50 files · Git tree `94408e84a132227e7adbba46c6aa54cc1d93c25d`
- [design-critique](https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/design/skills/design-critique) · 1 file · Git tree `7c246346e4e343637cc9a805df5ed87d34f74913`

## Follow-up

[See the revision of B, both new reader responses and the blind critique](B/revision/). The critic preferred the revision. Both readers understood the lesson.

## Results

The critic preferred **B (Pearl)** for revision. Its shape change stays legible at phone width and its arrow connects the original to the copy. A (Jade) states the diagnostic limit most clearly. C (Amber) makes the missing page visible. All three readers identified the distinction between available, supplied and used information. All three illustrations need larger supporting text at phone width.

[Read the full design critique](critique.md) · The reviewer saw neutral names only.

### A · Jade

![Illustration A](A/page.png)

**Fresh reader**

The model learned how to draw a roof during training. To know what color our cottage’s roof should be, it needs the project details. The app has both the old red-roof plan and the current blue-roof plan, and it chooses what to send each time.

If the drawing comes back with a red roof, the app might have sent the old plan, or the model might have overlooked the new one. I can’t tell which from the drawing alone. I’d check what the app could access, what it actually sent, and which details the model used in its reply.

### B · Pearl

![Illustration B](B/page.png)

**Fresh reader**

You changed the workshop window from square to round. The app has both drawings on file. The model learned about windows during training, but it needs the app to show it what changed in your project. At the top, it sees the new drawing and recommends a round window.

The two examples below show why a wrong answer alone can’t tell you what went wrong. In one, the model says “square” because the app sent the old drawing. In the other, it says “square” even though it got the new one.

My takeaway is to check three things separately when an answer seems out of date. What could the app find? What did it actually send this time? Did the answer reflect that information?

### C · Amber

![Illustration C](C/page.png)

**Fresh reader**

The robot has a whole filing cabinet within reach, but the app picks what lands on its desk for each question. It might get yesterday’s revised plan, the old plan, or neither. It uses what’s on the desk along with what it learned during training, and it can still miss a key change buried in a long document.

If the assistant kept following the old plan, I’d check whether the app could access the revision, which version it actually passed along, and whether the answer reflected the change. Those are three separate things.

