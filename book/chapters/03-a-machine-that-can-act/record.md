# Chapter 3 · Production record

*How did a machine that predicts the next token get a file opened?*

This question ends [Chapter 2](../02-what-the-machine-sees/README.md). It leads to [#494, What is an agent loop?](https://github.com/databiker/the-way-we-build/issues/494) and [#425, How does it decide what to do next, and when does it stop?](https://github.com/databiker/the-way-we-build/issues/425) in the [working outline](https://github.com/databiker/the-way-we-build/pull/672).

## Reproduce the comparison

Run [replay.py](replay.py) in this directory with Python 3.10+ and Jinja2 3.1.6 installed. Compare the complete output with [results.txt](results.txt). The replay needs no model account, network access or external files.

```sh
python3 replay.py
```

The [Chapter 2 brief](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/input.md) is embedded in the program and checked by SHA-256. We replace one 21-character phrase as in [Chapter 2's comparison](../02-what-the-machine-sees/record.md#reproduce-the-comparison). The answer key expects the single word earlier for A and later for B followed by a line feed. Each run gets a separate temporary directory. After the loop exits, we read the actual bytes in answer.txt and compare them with the key. We also check that the input file is unchanged.

The program includes selected methods from [mini-SWE-agent at 04d809c](https://github.com/SWE-agent/mini-swe-agent/tree/04d809ceab9df28f9adaed044884180159172930/src/minisweagent) with the [original MIT notice](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/LICENSE.md). It runs the tool-call parser, observation formatter and template, message preparation, loop and local completion check in a small test harness. See the source annotations for exact ranges. Initialization, the model substitute, error feedback and file operations are local to the demonstration. Optional media and cache paths are disabled.

The function `choose` constructs a response from prepared messages, a tool description and a fixed strategy. The function `operate` maps six exact strings to Python operations. It actually reads and writes files and attempts the missing read. It supplies the return codes, error wording and completion marker. It never runs a shell. We used no live model or complete agent installation.

## What happened

The two whole-file observations matched each other and the 10,278-byte content in the previous chapter. The focused responses covered lines 67–80 and matched the previous 1,145-byte results. The script already knew which lines to request. It illustrates the effect of recovering useful evidence and cannot measure how often a model would think to recover it.

The two guesses had identical prepared histories. Both submitted. Only A passed. Both focused runs submitted and passed. Cutting B's step limit from six to three left the same first three requests and actions, including the correct write. The loop ended before the submission request. A fourth call changed the recorded reason for stopping without changing the answer file.

An initial missing-file request returned a failure with its own identifier. The scripted recovery succeeded. Three requests lacking the command field stopped at the parser with no actions dispatched. The two kinds of failure leave different evidence and call for different repairs.

## How the chapter took shape

The investigation joined thirteen reader questions from the working map. We followed a single action through the system so that the reader could distinguish several decisions that might all be described as “the AI read a file.”

| Questions | Where they lead |
| --- | --- |
| [#424](https://github.com/databiker/the-way-we-build/issues/424), [#491](https://github.com/databiker/the-way-we-build/issues/491), [#492](https://github.com/databiker/the-way-we-build/issues/492), [#493](https://github.com/databiker/the-way-we-build/issues/493), [#582](https://github.com/databiker/the-way-we-build/issues/582) | Pages 1–3 follow the request, how a tool call can be learned or elicited, and which program attempts the read. |
| [#475](https://github.com/databiker/the-way-we-build/issues/475), [#476](https://github.com/databiker/the-way-we-build/issues/476), [#477](https://github.com/databiker/the-way-we-build/issues/477), [#494](https://github.com/databiker/the-way-we-build/issues/494) | Pages 4–5 distinguish the conversation, run, model call and tool action, then show what the next call can learn. |
| [#394](https://github.com/databiker/the-way-we-build/issues/394), [#425](https://github.com/databiker/the-way-we-build/issues/425), [#495](https://github.com/databiker/the-way-we-build/issues/495), [#496](https://github.com/databiker/the-way-we-build/issues/496) | Pages 6–8 compare rules with model decisions, exits with outcomes and freedom to investigate with permission to act. |

The [source review](reviews/text.md) and file experiment began separately. Source inspection tells us how one local implementation can run a command. We used scripted choices to isolate the effect of changing the second read. Holding the visible operations constant in [the comparison](next-move.png) makes a different point. Without the surrounding decision record, a list of actions cannot establish who directed them.

## Review trail

- [Text and technical checks](reviews/text.md) cover the initial revisions, exact manuscript hashes, original sources and independent replay. A missing path, a rejected command and a successful but incomplete observation call for different investigations.
- [Artwork](reviews/artwork.md) includes image-only readings, design review, diagram limits, original paths, reference images, generation prompts and transfer evidence. [Page design](page-design.json) pairs each heading with a scene and owl question.
- [Reader evidence](reviews/reader.md) preserves three independent AI readings, the weaker 3/4 assessment and a revised application question. The last reading demonstrated all four distinctions when prompted. A useful human check is to ask who supplied the line numbers and how to determine whether a proposed action ran.
- [Acceptance](acceptance.json) binds the final manuscript, scene and diagram files, replay, output, shared workshop and review evidence. A successful build confirms their integrity. Human editorial approval remains separate.

The first full preview exercised 29 pages at 320, 390, 768 and 1440 pixels, including page turns, keyboard navigation, reload, focus return and the missing-page link. The design reviewer then checked the revised pages on phone and desktop captures. The [reader workflow](../../../site/README.md#check-before-delivery) describes how to test the accepted book. The PR build runs the browser checks again without deploying.
