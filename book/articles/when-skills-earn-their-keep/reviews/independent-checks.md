# Independent checks

## Source check

Prompt: independently review the primary paper and identify numerical results, denominators, limitations, and evidence versus hypotheses for a reader asking what skill-library effectiveness means for industrializing AI. No edits.

Finding: "The paper’s central result supports a shift from skill libraries as reusable instructions to skills as validated operational components." The reviewer verified the motivating and factorial studies separately, identified the scope proxy and benchmark confound, and noted the 11.3 figure is percentage points, not relative percent. They verified the 60 rescues / 28 regressions, median calls, and baseline result. They emphasized that the deployment comparison also changes the instruction to use skills and that no industrial workflows were evaluated.

Decision: ACCEPT source mapping after incorporating caveats and preserving the untested hypothesis.

## Fresh reader

Prompt (no sources, rubric, production notes or prior conversation): read only the draft and its figures, explain what it teaches, what the evidence does and does not show, and what you would change for hundreds of similar tasks. Identify confusing parts.

Unaided reading: "skills are procedural experiments, not inherently useful features. More steps/activity can be unproductive; a useful procedure gets the agent to produce evidence covering the actual acceptance requirements. During R&D pay for judgment/discovery; once a check is trusted, implement it as a deterministic production gate, reserving models for novel work/exceptions."

The reader identified the 446 vs 382 comparison, 9/54 setting-level count and +32 net successes with nearly doubled calls, and explicitly did not infer universal efficacy or successful minimal-skill ablation. Applied it by proposing independent criteria, fresh repeated trials, comparable budgets, cost per accepted result and deterministic gates for trusted checks. Requested definitions, non-deterministic phrasing, an omitted-baseline note, direct regression/call counts, and a held-work path in the production figure. Initial header was still rendering.

Decision: REVISE → implemented requested changes, followed by editorial retest. No new blind reader test of final revision.

## Editorial

Prompt: assess article against the supplied reader question, primary source and publication purpose; flag material defects and evidence/inference confusion.

Initial decision: REVISE. Add the 8/11 vs 1/43 evidence with qualifications, describe the factorial setup and outcome flips, and include SP-Fix versus no library. Explain deployment prompt confound and soften enforcement wording. Make diagram outcomes benchmark-specific.

Final retest: "ACCEPT. The revised article addresses all material editorial concerns. It now accurately explains the diagnostic evidence, its limitations, the baseline comparisons, task-level regressions and execution costs. The illustrations distinguish benchmark outcomes from proven correctness and clearly mark the proposed industrial process." Optional copyedits to tool-call wording and source note were applied.

## Image-only review

Prompt: inspect five PNGs alone; describe the mechanism and implied conclusion, verify labels, axes and path integrity; then compare hero with the two actual references.

Reading: robot consulting a manual and gauging the same brass fitting. Reviewer traced comparable outcomes and effort in the first chart; shared diagnosis, divergent test adequacy and observed grading outcomes in the second; net task gain and more calls in the third; R&D, engineering control and held/pass production routes in the fourth. No consequential clipping, overlap, misleading axes or ambiguous paths.

Decision: ACCEPT at native sizes. Minor visual notes: slightly brighter hero, antenna close to edge, neutral versus amber call-bar coloring, amber arrowhead on red hold line. No material readability defect; no full shared-reader browser check.
