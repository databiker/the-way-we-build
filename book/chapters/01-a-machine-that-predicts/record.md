# Chapter 1 · Production record

**Disposition: ACCEPT for publication as the first editorial baseline.** Final targeted independent model reviews and separate grading passed; the historical candidate states below remain part of the record. No curriculum target was required. The [original production history](https://github.com/databiker/the-way-we-build/tree/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/experiments/publication-intent/chapter-01) includes the superseded figures and review rounds. The [current build instructions](../../../site/README.md) replace historical commands below.

## 1. Commission / discovery

Original request: write the opening chapter from the intent; why are we writing this at all? Previous pilot: What is an LLM?

Golden rule: the opening should establish the problem that motivates the whole publication and explain the computational component that creates both the opportunity and the engineering challenge. It should not begin with a product interface or imply an exhaustive AI curriculum.

Existing material inspected: [previous chapter](https://github.com/databiker/the-way-we-build/blob/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/lessons/chapter-01/README.md) and [opening section](https://github.com/databiker/the-way-we-build/blob/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/lessons/chapter-01/01-window/section.md), which begin with the Copilot interface. The earlier model explanation is useful but subordinate to that interface-led sequence. Reuse the distinction between model, runtime and tools; do not rewrite those existing lessons in place.

## 2. Research

Actual execution: one researcher, multiple direct web tracks, December 14, 2026. Read the four pinned research skill instructions (partial reads for Research Atlas, DeerFlow and Last30Days; Gemini instructions complete), plus repository synthesis and documentation writer instructions. These are **not four independently executed research skills**. The host has no discovered subagent tool; the available remote device has Python 3.10, no discovered Copilot/Codex/Claude executable or Transformers installation. Last30Days requires its own runtime and Python 3.12+; its engine was not run. No fabricated researcher reports or full landscape saturation claim. Use the following as manual evidence tracks.

| Track | Primary findings | Limits / intent decision |
| --- | --- | --- |
| Landscape / foundational evidence | [GPT-3 paper](https://arxiv.org/abs/2005.14165), abstract; [InstructGPT](https://openai.com/index/instruction-following/), methods and results. In-context tasks can be elicited without weight changes; post-training improves instruction following. | Historical studies, not current model comparisons. Establish why learned behavior matters; defer brand rankings and training taxonomy. |
| Mechanism / implementation | [HF generation tutorial](https://huggingface.co/docs/transformers/v4.34.0/llm_tutorial), Generate text; [decoding](https://huggingface.co/docs/transformers/v4.52.2/generation_strategies), greedy and sampling; [current text generation](https://huggingface.co/docs/transformers/llm_tutorial) shows tokenizer, generate, batch_decode. | Inspected documented API behavior; no executed model trace. Distinguish model scores, decoding and task correctness. |
| System and reliability | [Anthropic](https://www.anthropic.com/research/building-effective-agents), sections 1–4; [OpenAI harness engineering](https://openai.com/index/harness-engineering/), engineering role and constraints; [METR](https://metr.org/time-horizons/), methodology; [hallucinations](https://openai.com/index/why-language-models-hallucinate/). | Practitioner cases and bounded evaluations; not universal production guarantees. Motivate the gap between capability and dependable work without claiming the model cannot reason. |
| Recent frontier, manual search only | [OpenAI jagged frontier, Nov 18 2026](https://openai.com/index/research-acceleration-jagged-frontier/), introduction and task-level results; [eval-production behavior gaps, Nov 3](https://openai.com/safety-alignment/eval-production-behavior-gap/), outside 30 days, excluded from chapter. | First report is within 30 days and specific to OpenAI's internal work; no social source coverage. Keep one current example to motivate the question, not a news roundup. |

## 3. Synthesis

The primary contribution is the relationship between a model's flexibility and the engineering problem that flexibility creates. The model's learned parameters and current input determine possible outputs; runtime selection and orchestration turn them into proposed actions; independent evidence is required for task-level acceptance. Training, context, decoding, execution, and verification are distinct. The fact that a result is reproducible does not establish that it is correct.

Evidence supports the claims within the cited settings. No evidence here establishes an absolute division between conventional software and ML, that all LLMs are decoder-only, that all production tasks need agents, or that a particular harness guarantees reliability. Exclude those claims.

Golden rule decision: the chapter should go from purpose to mechanism and back to purpose. Avoid starting with tokens as an isolated lesson or narrowing into a fabricated project. Explain the mechanism first inside its own section and use real cases only to support the larger question.

## 4. Documentation / plan

Applied explanation-oriented structure from the existing documentation-writer skill (no separate service). Audience: curious practitioners, no ML expertise assumed. Outline: central problem → learned computation → generation → generalization and context → probability versus repeatability → model versus system → current evidence → scope of publication. No new curriculum mapping or exercise. No separate outline approval because the operator commissioned full execution.

## 5. Visuals / assembly

Reused the original approved workshop and model images directly from the repository. The clockwork object is explicitly a metaphor. Authored two literal SVG diagrams as a hybrid assembly (design guide allows literal diagrams). The generation figure uses schematic, unmeasured bars; the system figure illustrates one possible pattern, not a required architecture. No new generated artwork, no image transfer or independent style check claimed. Need visual review at reading size and neutral reader test before acceptance. The figures are stored with the draft. Chapter markdown is assembled; site publishing is intentionally not attempted for this candidate.

## 6. Evaluation

Author review only; not independent. Checks:
- Direct answer to why the publication exists: yes, opening and final sections make the question explicit.
- Mechanism: context, weights, next-token scores, selection and repeat are distinguished. Training and post-training are qualified.
- Engineering significance: task-level reliability is distinguished from repeatability; model/runtime boundary and evidence are explained.
- Prior coverage: previous opener inspected; new chapter changes the framing from product-led to question-led. Full inventory overlap review remains pending.
- Source limits: case studies are scoped, no current benchmark rankings or measured experiment claimed.
- Revision during self-review: added caveats about conventional software, probabilistic versus stochastic execution, model families and testing coverage; retained explicit simplicity principle.
- Pending: independent source/practitioner/editor judgments, neutral reader explanation, independent visual review, full research skill execution, CI/site validation, operator acceptance.

Reserve before independent reader review: give the assembled chapter alone, with no intent rubric or answer key. Ask what it is about and why it exists. Then ask the reader to explain the difference between the model and its surrounding system and whether identical incorrect answers would demonstrate reliability. Record verbatim responses, grade separately. Do not mark ready based on this proposed test.

## 7. Feedback / delivery

The stage trace shows how intent shaped actual choices, but not that it improved quality relative to the previous version. That requires fresh readers comparing both candidates under the same neutral questions. Keep this candidate on the draft PR. Do not publish or merge it.

Factory finding: pinned skills on historical branches and unavailable execution runtimes make actual independent research execution hard to reproduce. Treat that as an engineering gap, not a reason to label manual work as full execution.

### Mechanical validation

Fresh sparse checkout of `97255c5e4917e188dbdd891469e16a8213681d8f`: all five local chapter links resolved (workshop, model, two diagrams, record); both SVG documents parsed with Python ElementTree and declared viewBoxes. Exit 0. These checks establish file integrity only, not rendering, independent comprehension or editorial quality.

## Revision 2 · operator direction and focused improvement (December 14, 2026)

The operator endorsed the initial chapter's content direction while noting remaining gaps. This is acceptance of **intent**, not of technical completeness, visuals or final publication. The [endorsed-direction revision](https://github.com/databiker/the-way-we-build/blob/97255c5e4917e188dbdd891469e16a8213681d8f/experiments/publication-intent/chapter-01/README.md) remains immutable and is referenced by the root README. Do not turn it into a compulsory structure. Other subjects may require different approaches.

Focused author revision, not independent review:

- Depth: inspected the pinned [llm.c GPT-2 implementation](https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/train_gpt2.py#L65-L115), including attention, embeddings, forward/loss and generation. Added a concise mechanism explanation and source-level trace, rather than a fictitious task. No model execution claimed.
- Evidence and significance: rechecked the November 18 OpenAI report and added its three category-specific estimates with their internal-setting limitation. Made task-level acceptance and consequences explicit. A plausible response, stable output or overall average is insufficient evidence of a dependable workflow.
- Continuity: identify the next question (what actually reaches the model) as a consequence of the mechanism, not a mandated curriculum sequence.
- Communication: retained two schematic figures, which already express the generation loop and system boundary. No new art needed for this revision; render and independent review are still pending. Preserve the approved artwork.
- Scope: avoid a full transformer tutorial, model-brand survey, or context-engineering chapter within this opening. New detail is limited to what explains the engineering challenge.

Acceptance remains pending. The original neutral reader checks still apply. For comparison, give fresh readers the endorsed-direction revision and current candidate separately, without the operator's verdict, and compare their understanding of the mechanism, engineering significance, and natural next question. No independent reviewer or reader execution is claimed here. Do not create an additional curriculum or batch of work orders based on this revision alone.

## Revision 3 · visual and reading experience

Golden-rule decision: illustrations should expose the generation mechanism and the engineering boundary, not displace the opening purpose. Replaced the original schematic SVG plates in the chapter with two 1122 × 1402 hybrid illustrations assembled from existing approved artwork (desk, model, notes, apron, inspecting Operator), labeled explicitly and generated reproducibly by `scripts/preview_publication.py --make-plates`. The original SVGs remain as history. This is a hybrid technical diagram approach, not a fresh generative-illustration run or independent art approval. Rechecked OpenAI's November 18 report (79%, 35%, 25%), METR's method and limitations, and OpenAI's February harness report against the primary pages. Added token IDs and normalized probability clarification. No new research agent execution is claimed.

Rendered the chapter using the existing Option D template, with a clearly labeled candidate-only renderer, without modifying the production acceptance gate. Reviewed desktop and phone screenshots and the actual two plates in the author session. First render delayed the purpose behind a decorative illustration, treated decorative art as a zoomable diagram and applied the drop cap to the subtitle. Moved the workshop after the opening argument, removed the duplicate clockwork illustration, reserved zoom for the two teaching plates, and made the drop cap start the prose. Adjusted the loop arrows and trained-model label. Rebuilt and retested.

Browser checks on the revised candidate (Chromium / Playwright, 320, 390, 768, 1440 px): at each width, cover → chapter → reading worked; all article images loaded; two diagrams opened, fit-width and zoom controls responded, Escape closed them and focus returned; eight section links populated and the first navigated; no horizontal overflow, page errors or HTTP errors observed. Exit 0. Reviewed the revised 390 px screenshot: the purpose leads the reading. This is a functional/browser check and author design review, not an independent evaluation of comprehension or visual quality.

Reproduce the preview after installing `site/requirements.txt` and the DejaVu Serif fonts: `python3 scripts/preview_publication.py --out _candidate` (optionally `--make-plates` to regenerate the committed PNGs). Serve `_candidate` locally. This deliberately does not use or weaken the accepted-lesson renderer; it is not the public site. Do not confuse a successful build with an accepted publication.

**Remaining gate:** no independent model/reader execution environment was available (no installed model CLI or configured model API credentials discovered; independent research skills also remain unexecuted). Technical/editorial independence, neutral reader testing and independent visual review remain pending. Preserve REVISE status. No merge or public deployment.

## Revision 4 · independent review and feedback

Installed GitHub Copilot CLI 1.0.126 in an isolated temporary workspace. Existing OAuth authentication worked when supplied through the supported environment credential path (automatic GitHub CLI fallback failed). No credential is stored in this repository. Four fresh sessions, plus a follow-up in the same reader session, used GPT-6.1-sol, disabled custom instructions, built-in MCPs, session history sync, and memory by default. The reader saw chapter text (production-record link removed) and two technical plate attachments, not the operator intent rubric or previous judgments. The technical reviewer received a coordinator-checked source packet, including pinned GPT-2 code; it did not independently retrieve primary sources. The editor received the canonical intent, and the visual reviewer saw only the plates. Original prompts, responses, session-ID hashes, candidate revision and usage receipts are in [reviews/round-1](https://github.com/databiker/the-way-we-build/tree/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/experiments/publication-intent/chapter-01/reviews/round-1/). Same reader first and application turns have the same session hash. These are independent model sessions, not independent human experts; the reviewers used the same model family. No full independent research-skill run is claimed.

Results: the reader identified the gap between impressive AI output and dependable work without being told the thesis; it distinguished model and system, repeatability and correctness, and context as an engineering lever. Its application answers were consistent with the reserved checks; separate grading pending. It asked how verification itself becomes trustworthy. Technical and editorial reviewers returned REVISE (benchmark scope and source coverage, depth of prediction-to-useful-artifact explanation, limits of checking, numerical evidence context, repetition). Visual reviewer returned REVISE for both plates (converging input arrows, unexplained logits conversion, abstract candidates, conditional retry versus terminal hold, permission and verification mechanisms).

Responded to the actual findings rather than broadening scope: shortened code discussion; explained prediction-to-artifact connection and limits; clarified code/model/person verification and unresolved outcomes; replaced precise internal task rates with the qualitative contrast and defined observation interval/zero intervention; clarified METR time-horizon definition and scope. Reopened HF generation tutorial, OpenAI hallucination article, Anthropic's note and METR's update date/status to verify cited claims. Revised the two plates with separate arrows, toy token sequence and normalized scores, permission and observed-result path, and three distinct outcomes with only retry looping. This addresses the first-round findings but does not establish final acceptance. Retest the exact revised artifact.

## Revision 5 · independent retest and scoped correction

Second round tested exact revision `8e76fd9c4594047b4d91069448e50fd72e4bb23c` in fresh sessions. [Raw review evidence and receipts](https://github.com/databiker/the-way-we-build/tree/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/experiments/publication-intent/chapter-01/reviews/round-2/) include technical, editorial, visual, unaided reader, same-session application, and a separate grader. The grader gave four explicit passes: capability versus dependability, model versus system, repeatability versus correctness, and context influence versus guarantee. This is evidence from a model reader, not human validation. The technical reviewer accepted within coordinator-supplied source-packet scope; the editorial and visual reviewers requested revisions. The reader still wanted a better intuition for prediction-to-reasoning and concrete context selection, appropriately open questions for subsequent investigation.

Decisions against intent: retained foundational mechanism detail despite the editor's preference for compression; made acceptance conditions, permissible failure and evidence for the checking/recovery system explicit; shortened the transition and repetitive METR conclusion. Corrected diagram attention wording and stop condition, added direct-answer bypass and conditional tool path including permission denial as evidence, distinguished terminal hold from retry, and cleared the crowded footer. The reported probability-bar defect was not accepted: source lengths are 320, 192 and 128 pixels, exactly proportional to 50%, 30% and 20%; this is an evaluator error, not a reason to distort the graphic. All changes are narrowly scoped to the actual findings. No new topic or structure introduced. The revised files build; independent acceptance is not carried forward to a changed artifact automatically.

## Revision 6 · acceptance and stopping rule

Targeted independent regression reviews of exact revision `6c8f3b3142d02262b265879b76840dcd498052e5` returned ACCEPT for technical (source-packet scope), editorial and both illustrations. A fresh reader independently identified the capability/dependability distinction; a separate grader passed all four reserved checks. See [round 3](reviews/round-3/) and [content-bound acceptance receipt](acceptance.json). The reader still asks about reasoning, independent checks and context selection: these are subsequent investigations, not blocking defects. Stop the chapter revision loop. The operator authorized publishing this chapter on Pages. This is an editorial baseline, not a claim of human validation, independent source retrieval by the reviewer, or four independently executed research skills.

## Revision 7 · Workshop diagram

The [system diagram](system.png) now serves as the [reference for in-page diagrams](../../../design/README.md#workshop-diagrams). Brass pipes carry the actual branches. A direct answer bypasses tool execution, both routes reach review and the retry pipe returns to the first step. The [diagram review](reviews/system-diagram.md) records the changes, independent readings and remaining phone-size limitation. The prior chapter and reader results remain the baseline for unchanged material.

## Revision 8 · Token generation and probability

Page 3 follows a token through [one round of generation](generation.png). Page 5 uses the same three choices to [compare two ways to select a token](probability.png). The gray sky outside the workshop lets the reader check the repeated answer against independent evidence. The [review](reviews/token-diagrams.md) records why we clarified the three-token example and the open slot. The rest of the chapter retains its earlier reviews.

## Revision 9 · Diagrams within the page

The chapter page carries the book and chapter labels, so the diagrams can start with the mechanism. We removed the paper frames, ornaments and repeated headings. The [token diagrams](reviews/token-diagrams.md) state the example’s assumptions where the reader needs them. The [system diagram](reviews/system-diagram.md) remains the [visual reference](../../../design/README.md#workshop-diagrams). Zoom opens on a light background so the transparent figures stay legible.

## Revision 10 · The talking owl

The [owl](../../../design/README.md#the-talking-owl) speaks directly to the reader at the end of all nine pages. The [original guide](https://github.com/databiker/the-way-we-build/blob/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/guides/retrying-a-work-order/retrying-a-work-order.png) supplied the open beak, raised wing and shelf. The reader places each line from [the page design](page-design.json) in a speech bubble. On page 5 the owl invites the reader to look out the window and check the repeated prediction.

A fresh model reader saw the endings alone and identified the speaker and each page’s main idea. The reader needed context for the Worker on page 8, where the illustration shows him at the desk. A separate model reviewer compared the endings with the reference and the nine passages and accepted the artwork and wording. A new desktop check after the page turn confirmed that page 3 reaches full opacity. These checks cover the page endings only. The chapter text, sources, diagrams and header scenes are unchanged.
