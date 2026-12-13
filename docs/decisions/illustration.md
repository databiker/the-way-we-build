# Illustration decisions and regression record

## 006 · Restore both Anatomy references

This owner-directed change restores the handoff in 001. It supersedes the reference restrictions in 003 and 004. The illustrator gets the original request, the canvas requirement, the full research and both complete Anatomy illustrations. These examples show the level of detail and how pictures can explain a mechanism. Leave the layout open. The builder verifies both files and their order. The [worktree trials](../../experiments/git-worktrees/README.md) document the previous method. This change makes no claim of measured improvement.

Keep the size checks in 005 and separate reviews. The visual evaluator can compare against the same two examples. The fresh reader still gets only the new export.

## 005 · Check the source before fitting it to the page

Owner-directed change to 004. The builder adds the publication format to every request while leaving the composition open. The [first caching render](../../experiments/prompt-caching/first/original.png) was 1536 × 1024. Fitting it to the right canvas hid the failure. Reject sources whose width divided by height differs from 0.8 by more than 2% before export and on review of retained originals. This allowance accommodates small renderer rounding differences. The final export still requires exactly 1122 × 1402. Geometry alone cannot detect blank bands painted inside an image or establish legibility.

[Worktree trial](../../experiments/git-worktrees/README.md) · One new topic tests the workflow. It cannot establish a general improvement in quality.

## 004 · Separate the book’s style from page composition

Historical setup before 006. Decision 003 still governs separate evaluations. The fixed first image is the [visual identity specimen](../../design/references/visual-identity.png). Its paper, ink, colors, lettering and materials belong to the series. Its placement of objects, example lettering and ornaments carry no requirements for a new composition. The world overview describes recurring subjects and remains optional.

The builder verifies the original specimen and reserves the first of five image slots. Choose the remaining artwork for the question. Never add the specimen manually or append design instructions to the request. A replacement specimen requires a reviewed change to its pinned Git blob and a comparison against the old version. Assess family resemblance independently of visual explanation, legibility and reader transfer.

[See the controlled inputs and results](../../experiments/visual-identity/README.md). This is an owner-directed trial. The matching prompt and research allow comparison, but replacing a single asset and resampling cannot establish a general effect.

## 003 · Give earlier work to the evaluator

Supersedes the fixed illustrator references in 001. Choose the visual language that fits the question. The illustrator receives the original request, complete reviewed research and their choice of design assets. Keep finished pages, scores, reviewer notes and layout directions out of that handoff. A design overview is optional. No character or composition is mandatory.

The unaided reader gets one export. A separate visual evaluator gets the new image and at least two earlier pages. Compare what the pictures explain. A novel composition can win. Do not grade similarity to a template.

## Run the hooks

Work from the repository root. For illustrated jobs set `g=guides/<guide-id>` and `s="$g/source"`. Keep all evidence with the guide. Existing text-only work stays text-only. Stop at the first failed check and repair its cause.

### Before research

Save the verbatim `request` and the question the research should resolve as `research_question` in `source/request.json`. Run `python3 scripts/guide_hooks.py research "$g"`. Only these two fields go to research. Reserve transfer questions separately. Save complete research in `source/research.md` with primary links, qualifications and limits. Add a `source_check` to request.json describing the verification. Keep this and any comparison choices private.

### Before illustration

The builder supplies [Agent](../../design/references/anatomy-of-an-agent.webp) and [Harness](../../design/references/anatomy-of-an-agent-harness.png) automatically. Optionally append up to three original characters, objects, places, backgrounds or the [design overview](../../design/references/the-world-of-the-way-we-build.png).

```sh
request=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["request"])' "$s/request.json")
python3 scripts/illustration_packet.py "$request" "$s/research.md" > "$s/actual.json"
python3 scripts/guide_hooks.py illustrate "$g"
```

If using optional assets, append their paths after the research file. Use the returned prompt and attach the actual files in image order. Keep the actual argument record. If they differ from the approved packet, stop and reconcile them. Never send the evidence JSON as creative instructions. On a revision keep failed renders and feedback in the experiment log. Rerun the checks for the new export.

### After illustration

With Pillow 10 or newer run `python3 scripts/export_guide_canvas.py original.png "$g/$(basename "$g").png"`. Regenerate on aspect failure. Save the publication export as `$g/<guide-id>.png` and the distinct original as `$s/<guide-id>-original.png`. When identical, one file suffices.

1. Run `python3 scripts/guide_hooks.py reader "$g"`. Open the actual image in a fresh session with the returned question only. Capture the unaided answer before asking the reserved probe. Save `reader.json` under source with the export hash in `export`, the answer in `unaided`, then `probe`, `application`, `inferred` and an independently assessed `verdict` of pass or hold.
2. Run `python3 scripts/guide_hooks.py compare "$g" > "$s/packet.json"`. The command creates or replaces the reserved preview at `source/phone.png`. Commit it with the evidence. The evaluator opens `phone.path` at native size, then the actual candidate and every file in `earlier` at equal width. Keep the reader’s answers and previous verdicts private. The defaults are Anatomy of an Agent and Anatomy of an Agent Harness. To vary the comparison, set `compare` in request.json to an array of at least two distinct earlier guide PNGs or finished design references before evaluation. Choose examples for relevant teaching strengths. Include contrasting approaches when useful.
3. For each earlier page record what the new image does better, what it loses and the visible evidence. If there is no gain or loss, say why. Cover the paragraphs and trace the mechanism. Inspect what a second look reveals, the factual accuracy of symbols and arrows, and readability at phone width. Judge whether the page belongs in the same book on those merits. Do not require a cutaway, a robot, a particular density or a repeated structure.
4. Save `source/comparison.json` with the full packet object in `packet`. Under `comparisons` key each entry by the exact earlier path with `gain`, `loss` and `evidence`. Add top-level `mechanism`, `second_look`, `readability`, `accuracy` and `verdict`. Only pass or hold. A material issue holds the page even if readers pass.

### Before PR and merge

Run `python3 scripts/guide_hooks.py pr "$g"` before proposing a finished guide. Commit the source evidence and link the image and research from the guide README. Preserve held attempts outside the publication tree. Run `python3 scripts/test_illustration_packet.py` and `python3 scripts/guide_hooks.py merge BASE HEAD` with the fork point and candidate checked out. GitHub’s validation job repeats these on PRs. The two pre-hook experiments in this stacked PR are excluded only while unchanged from 0f3a964. The historical commands for the tool-call trial belong to its recorded revision.

The scripts validate records, links to inputs, file identity, evidence fields and both verdicts. They cannot authenticate a reader, see an external tool call, establish factual accuracy or judge taste. Local stages run through the factory commands. The PR check catches missing records if those commands are skipped. Making a failed check block the merge button requires repository rules.

## Before changing the factory

Link this decision in any proposal affecting research, illustration or acceptance. Run the contract test. Compare the current and proposed methods on the same fresh request, frozen evidence and available artwork, varying only the proposed change. Have an independent reviewer compare anonymous outputs against both benchmarks and separate readers attempt the same unseen question. Record losses as well as gains and link the actual outputs. A single successful render cannot establish a general improvement. Record owner-directed changes separately from measured improvements. Append a superseding decision and keep this history.

## History

### 001 · Preserve the illustrator’s freedom

The [first memory page](../../guides/agent-memory/agent-memory.png) passed a transfer question despite a decorative illustration. The next trial restored both references and removed the prescribed composition together. Those changes cannot be isolated. The original default sent both finished Anatomy pages. Decision 003 moved both to review to avoid anchoring future compositions.

### 002 · Anatomy of a Tool Call

[First render and review](../../experiments/tool-call/README.md) · [Revised candidate](../../guides/anatomy-of-a-tool-call/anatomy-of-a-tool-call.png)

Both readers understood the difference between an action request and evidence of success. Reject the first version. A decorative checklist and malformed code obscured who acted. The independent review caught a failure the reader test missed. A specific correction yielded a visible return path, but left small captions and an ambiguous loop. Hold for review. Keep the default unchanged. This trial does not isolate prompt effects from variation in rendering.
