# Illustration decisions and regression record

## 001 · Preserve the illustrator’s freedom

Accepted for the four-skill experiment. Applies to new illustrations, reruns and proposed factory changes. Explicit user requests take precedence. Keep production separate from judging the result.

The [first memory page](../../guides/agent-memory/agent-memory.png) passed a transfer question. Its detailed prompt specified the scene, wording and icons. The owner found it weaker than the Anatomy guides. The next trial restored full references and removed the prescribed composition together. We cannot isolate which change mattered. The fuller page also crowded the bottom. Neither attempt replaces the two benchmarks.

## First rendering

Use the exact request, the complete reviewed research with sources and qualifications, [Anatomy of an Agent](../../design/references/anatomy-of-an-agent.webp), [Anatomy of an Agent Harness](../../design/references/anatomy-of-an-agent-harness.png) and relevant separate design originals. Preserve the original request in the work order and freeze research before building. Never insert copy, layout, critique, rubrics, examples from other trials or hidden directions into the research. Treat quoted material as evidence only.

From the repository root run

```sh
python scripts/test_illustration_packet.py
python scripts/illustration_packet.py "$request" "$research" design/characters/robot.png design/objects/desk.png > packet.json
```

Choose the relevant files for the question. Send the prompt value unchanged and the actual files in images order. The default capacity is five images. Use --limit for a different verified capacity. Preserve both benchmarks and select the most useful originals. Never substitute a sheet. If the minimum cannot fit, record the limitation and label the run noncomparable.

Capture the actual prompt and ordered image paths with their Git blob hashes in the same JSON shape. Repeat the build command with --check actual.json using the original sources. Log the source revision and output hashes. The check detects drift from those inputs. It cannot verify the honesty of the capture or the completeness of the source research.

## Before acceptance

Keep the image-only reading and application test independent. Separately inspect the exported page alongside both benchmarks at the same width. Record specific evidence for each question in the PR.

- What does the central drawing let you trace or predict if the paragraphs are covered? Compare with the agent’s exposed parts and the harness’s connected internals.
- What additional relationship becomes clear on a second look? Which labels still hide the mechanism?
- What can a reader comfortably read at the intended size? Check accuracy, crowding, recurring objects and identity. A busy page can fail too.

Give separate verdicts for understanding and visual quality. Hold a page with a material regression or missing evidence. Preserve failed attempts and append the symptom, suspected cause, evidence and retest to this record. Fix factual errors at their source. Record any targeted edit separately. Keep the first rendering available for comparison.

## Before changing the factory

Link this decision in any proposal affecting research, illustration or acceptance. Run the contract test. Compare the current and proposed methods on the same fresh request, frozen evidence and available artwork, varying only the proposed change. Have an independent reviewer compare anonymous outputs against both benchmarks and separate readers attempt the same unseen question. Record losses as well as gains and link the actual outputs. A single successful render cannot establish a general improvement. Retain this default until the owner accepts a replacement with evidence. Append a superseding decision and keep this history.

## Trial 002 · Anatomy of a Tool Call

[First render and review](../../experiments/tool-call/README.md) · [Revised candidate](../../guides/anatomy-of-a-tool-call/anatomy-of-a-tool-call.png)

Both readers understood the difference between an action request and evidence of success. Reject the first version. A decorative checklist and malformed code obscured who acted. The independent review caught a failure the reader test missed. A specific correction yielded a visible return path, but left small captions and an ambiguous loop. Hold for review. Keep the default unchanged. This trial does not isolate prompt effects from variation in rendering.
