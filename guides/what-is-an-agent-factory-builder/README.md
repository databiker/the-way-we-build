# What is an agent factory builder?

An agent makes a good illustration. A week later a fresh agent picks up a different question. What did the first worker have to discover for itself? What should already be on the desk? Which decisions should the next worker be free to make?

An **agent factory builder** designs how a team can repeatedly get useful work from agents as the assignments change. In this factory, agents do the work. The person asking for a guide gets a page they can learn from. The people making the next guide get a working environment, a method they can reuse, and a record they can inspect when something goes wrong. *Factory builder* is this book’s description of the work; you can do it within your current role.

![A real discussion-to-issue handoff from Peli’s Agent Factory sits above a proposed guide workshop. An illustrator leaves a source question on an issue. A researcher returns a passage and a narrower claim. The builder inspects the handoff and resulting page.](what-is-an-agent-factory-builder.png)

## What one run can leave another

GitHub Next and collaborators describe Peli’s Agent Factory as a collection of agentic workflows they built and operated. One workflow, Discussion Task Miner, identifies actionable work in discussion threads. In a documented run, a discussion led to an issue asking for tests for a particular compiler file. A later coding agent produced a pull request adding the tests. The issue gave the next worker something specific to act on; the PR gave a maintainer a change to inspect. You can follow those transitions yourself. [Factory tour](https://github.github.com/gh-aw/blog/2026-01-12-welcome-to-pelis-agent-factory/) · [Workflow source](https://github.com/githubnext/agentics/blob/main/workflows/discussion-task-miner.md) · [Discussion #13934](https://github.com/github/gh-aw/discussions/13934) · [Issue #14084](https://github.com/github/gh-aw/issues/14084) · [PR #14129](https://github.com/github/gh-aw/pull/14129)

## Try that choice at the illustration desk

The middle of the picture is a proposed design for this workshop. An illustrator has drawn an arrow between two steps. The arrow says one causes the other. The source describes both steps, but what supports the connection?

If the illustrator can open the source and settle the question in a minute, keeping the work at one desk preserves context. A separate research assignment earns its cost when someone needs to investigate and the illustrator can leave a question precise enough for another worker to answer.

| Builder’s decision | How two fresh sessions could carry it out |
| --- | --- |
| What survives the first session? | On the existing guide issue, link the exact draft, identify the arrow, and write the claim it would make. Mark the issue ready for research. |
| Who picks it up, and with what authority? | A scheduled run selects that issue and reads the linked draft and source. The researcher can amend the brief and cite evidence. Publishing the guide is a separate decision. |
| What counts as an answer? | The researcher supplies the relevant passage and says what it supports. If the connection can’t be established, recommend removing the arrow. Either result gives the illustrator a next move. |
| How does work resume? | Mark the same issue ready for illustration. A later worker opens the named draft revision, reads the answer, and revises the page. |

A label can route an issue. It can’t tell the researcher which claim is in doubt. A source link can get the illustrator back to the paper. It can’t tell them why the arrow should change. Designing what those workers must leave each other is part of the builder’s craft.

## How would you know you built a better factory?

Follow a revised page through one real job. Did the researcher resolve the question? Did the finding reach the draft that shipped? Can a reader looking only at the illustration explain the relationship accurately? If the source was sound but the published image still teaches the old claim, inspect which draft resumed. Training the researcher to search harder would leave that failure untouched.

Then examine what the handoff cost. If most questions could have been settled from material already at the illustrator’s desk, put the source within reach and let one worker finish. The builder’s tools include permissions, work orders, references, triggers, checks, and records of previous runs. Knowing which one to change comes from tracing where a real assignment stopped producing a useful result.

[Next: What is my role when AI can do more of the work?](../what-does-the-engineer-do/README.md)
