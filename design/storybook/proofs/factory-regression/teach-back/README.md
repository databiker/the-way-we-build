# One shared environment for three workshops

![Reading-size candidate](reading-size.jpg)

[Full-resolution original](illustration.png) · [Producer’s target recorded before generation](https://github.com/databiker/the-way-we-build/blob/5fea57258f52d55de06c065d556e75c0f107bbc2/design/storybook/proofs/factory-regression/teach-back/target.md) · [Exact generation prompt](prompt.txt)

## Run

The producer received the same one-sentence work order and the [illustration skill at the tested revision](https://github.com/databiker/the-way-we-build/blob/70b0d7e6e00b8d7aa84f9a00689a98bf51da21dd/.github/skills/design-illustration/SKILL.md) in a session with no inherited conversation. Its intended answer and anticipated mistaken reading were committed at `5fea57258f52d55de06c065d556e75c0f107bbc2` before it was released to generate. The producer chose its own scene. One whole-page generation received the actual master reasoning-effort, Parquet, and Data Lake originals, in that order. Their respective Git blobs are `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`, `a512c26c7518fee1c7e415d1de3057bd8b8a3268`, and `00731137b50f0be68e1a4383d9bcbe93923b9c49`. Original PNG blob: `9f24c458164d6e5a76da5f7328ab27e6b6a08f4f`.

## What the observer said before seeing the target

A separate fresh reader saw the full 836-pixel-wide page under a neutral filename, with its labels visible. Asked what it taught, what on the page supported that reading, and what else it might mean, the reader replied:

> I read this as three groups working on the same sales total, each asking a different question. The data workshop checks whether the orders match the source. The semantic workshop decides which orders count as sales. The application workshop makes sure a user can trace the total back to the orders behind it. The signs gave me those distinctions. The beam under all three says they share tools for agents, running checks, and human review. The subtitle says engineering builds that workspace and domain stewards decide what good work looks like.

> I could also read the booths from left to right as three steps that every order goes through. The shared roof makes me think the groups can work alongside one another, but I can’t tell whether there are handoffs. I also can’t tell who reviews a failed check or what happens next.

## Comparison and disposition

The reader identified the common engineering environment and recovered all three different standards from the same orders example. They correctly assigned the choice of standards to domain stewards. The anticipated universal-test reading did not appear. After inspecting the saved target and all three visual references, the reviewer passed this candidate as a standalone teaching test. One uncertainty remains about whether the workshops are also sequential steps. Neither their execution order nor failed-check routing was part of the teaching target.

The generator borrowed the “Data Foundations” series label from the reference pages. Remove it before publication unless that series assignment is confirmed. This proof records the exact page the observer saw. A single reader’s result tests the intended lesson; it does not establish repeatability or the user’s aesthetic preference.

## Follow-up: what can a reader explain about the engineering?

The original observer’s result above stands for the recorded target. A subsequent independent comparison asked a different question: could a reader use the page to explain the engineered system in a new case? This was a retrospective comparison, not a second blind response.

For a refunds workshop, the three order examples suggest concrete local checks: reconcile refund records with their source, define which refunds count, and let a user trace the total. The candidate depicts shared infrastructure and names tools, checks and human review. It leaves the mechanism connecting them to a reusable workflow to the reader. The user’s preferred “Who engineers the factory?” page names harnesses, context, tools, orchestration, validation and recovery, with arrows from one system to three factories. That gives a fuller account of the engineering deliverable, while the role labels and general quality bar teach less about the specific standards stewards supply. Its icons also leave the operation of those capabilities implicit.

Disposition: the candidate demonstrates distinct stewardship on common infrastructure. The engineering explanation is partial. A focused improvement would show one reusable capability at work across two domains, with a different steward-defined rule in each. This finding concerns conceptual depth; it does not call for an implementation tutorial.
