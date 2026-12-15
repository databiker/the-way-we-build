# Chapter 3 · Editorial and technical checks

**Editorial · ACCEPT after revision**
**Technical · ACCEPT after revision**

Separate AI reviewers checked the text and the implementation. Their scopes and findings are summarized here. The [reader test](reader.md) and [visual review](artwork.md) were separate sessions. No human reading or live model trial is claimed.

## What the reviewers checked

The editorial reviewer compared the guiding question with Chapter 2’s last line, the book introduction, the preceding chapters, the publication standards and [the original question about the loop](https://github.com/databiker/the-way-we-build/issues/494). The technical reviewer independently fetched [the experiment](https://github.com/databiker/the-way-we-build/tree/46681c28372d5ac371807a9a57f8f80bcfd1553d/book/chapters/03-a-machine-that-can-act), reopened the sources and ran both fetched and staged copies. The reviewers separately rechecked the revised pages and the nine takeaways.

| Candidate | Markdown SHA-256 | Decision |
| --- | --- | --- |
| First draft | `6a4322ec77874d3c83e777d1beb4ab2c4d0e99141541a2956fbe227ea593d401` | REVISE |
| [First illustrated text](https://github.com/databiker/the-way-we-build/tree/0025b7749f2afdf4d8d587ac510bb6a89f4c73c9/book/chapters/03-a-machine-that-can-act) | `c94703eb95c2b8fd3dd19386f28bd8c4999272adeff3407648c434c57d5ad929` | ACCEPT for technical and editorial scope. Reader feedback prompted another edit. |
| [Final text](https://github.com/databiker/the-way-we-build/tree/e64712d36b68860535b00815d004f925c6873f8a/book/chapters/03-a-machine-that-can-act) | `1c91a4efafdaaed4835b7c18eff58c0ea54e20a7d6e9ad744108aa0ab32d56e2` | ACCEPT on both retests |

The page design SHA-256 changed from `0bcd2805dafbd4293d302d8207b838736041a4e21ae3371042f0785867e1d650` to `4876029b19f13d58a933cf73d33ee69eb7c237ecdc3e3cbcc51c115079a76987`. Only its manuscript digest changed. The final technical check covered the three diagram PNGs and takeaway meanings. The editorial check covered the wording and placement of the takeaways.

## Editorial findings

The chapter asks how one request can set off several actions, who chooses them and how we know they worked. The first draft made readers reconstruct the next model input themselves. It also said two runs took identical steps despite their different endings.

- Page 3 now names the parser when it first reads a response. The permission decision remains separate. The final revision asks what actually ran and directs the reader to compare execution evidence with what reached the model. Access to such a record depends on the application.
- Page 4 now carries the question, tool description, earlier request and matching result into the second call and supplies a directory listing to the third. A missing path leaves the cause open. We have no evidence of a move.
- Page 5 now puts the scripted policy and supplied line numbers before the results. The earlier brief earns its place by showing how a second action changes the available evidence. The two error cases distinguish a rejected request from a failed read.
- Page 7 limits the comparison to the **first three steps**. Only one of those two runs requested submission. Page 8 addresses [the project search and documentation comparison](https://github.com/databiker/the-way-we-build/issues/425). A local search can identify a template and versioned documentation can explain a setting.

The framing still works without the experiment. It explains the boundary between requesting and performing work, where to allow exploration, and why a person may retain publication authority.

## Technical evidence

The reviewer compared the source ranges, template, exceptions and MIT notice with [mini-SWE-agent at 04d809c](https://github.com/SWE-agent/mini-swe-agent/tree/04d809ceab9df28f9adaed044884180159172930/src/minisweagent). The adapter offers one tool. The parser checks its name and the presence of a command. Interactive confirmation may stop execution. The local implementation uses a shell. A tool label by itself cannot identify which shell ran.

- **Input.** The [original brief](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/input.md) matches the embedded text. The replacement spans 21 characters at zero-based offsets 5,642–5,662 within the 674 omitted characters at 5,000–5,673.
- **Transformation.** Independent rendering of the whole 10,674-character briefs produced identical 10,278-byte messages. The focused sections each held 1,094 characters and produced different 1,145-byte messages. The four digests match [Chapter 2](../../02-what-the-machine-sees/record.md#reproduce-the-comparison).
- **Execution.** With CPython 3.13.5 and Jinja2 3.1.6 the reviewer reproduced the 2,025-byte [trace](../results.txt) twice, including two deliberately failing answer checks. The missing read produced code 1, while three malformed requests dispatched no actions. Additional probes covered a missing call, unknown tool, a placeholder for an unexecuted action and the completion marker and status.
- **Interpretation.** [Toolformer](https://arxiv.org/pdf/2302.04761#page=3) describes filtering training examples by their effect on later prediction. [ReAct](https://arxiv.org/pdf/2210.03629#page=3) describes prompting a frozen model with examples. [Function calling](https://developers.openai.com/api/docs/guides/function-calling#tool-choice) supplies a separate example of tool constraints. [Building effective agents](https://www.anthropic.com/research/building-effective-agents) distinguishes who directs the work. The chapter states its own counting convention for a turn and a step.

A fresh reviewer inspected the committed chapter, page design, program, record and results at `640b920`. All seven outcomes agreed with the code by inspection. Separately, the editor ran the recovered program with Jinja2 3.1.6 and compared every output byte against the committed trace. These checks cover the selected methods and the six Python operations. The script already knew which lines to read. No result estimates how often an actual model would choose them.
