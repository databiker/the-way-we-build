---
name: create-design-element
description: Create, vary or reuse a standalone storybook character, pose, object or place for The Way We Build. Use for requests for individual design elements, including requests phrased only as a concept. Route complete guide illustrations to design-illustration.
---

# Create a design element

1. **Find the meaning.** Start with [the design language](../../../design/README.md#choose-the-artwork). Identify the concept, its visual cue and what should stay fixed. If a standalone asset already works, return its path and reuse it. A slide marked “example” is a reference only. For an unmapped concept, propose the simplest recognizable cue and flag it as a proposal in the PR.
2. **Use the originals.** Follow the [reference standard](../../../docs/visual-guide.md#canonical-oracle-set). Inspect the three originals and the nearest related element. Supply the actual identity image, relevant technical or scenic reference and related artwork to generation. Preserve the character or object across variations. If the user asks only for a brief, stop at the brief.
3. **Isolate the subject.** Create one original per requested element. For a character or prop, request a fully visible silhouette with a little margin, transparent background and no baked-in text, labels, setting or extra props. Keep a requested place together. Skip guide layouts, example pages and contact sheets.
4. **Check the element.** Inspect the original at reading size against the owl. Verify transparency and check for clipped edges on light and dark backgrounds. Ask a [fresh reader](../review-publication/SKILL.md#fresh-context-review) what they recognize before giving the intended meaning. Then compare the exact element with the references and design table. For a variant, check that only the requested property changed. Review the element on its own.
5. **Keep one copy.** Preserve [original bytes](../transfer-image-asset/SKILL.md) in the existing `design/characters/`, `design/objects/` or `design/places/` folder. Get human approval before replacing shared art. Link the file in the same design table and record any new meaning or limit there. Put source revisions, actual generation inputs, verified blob and review outcome in the PR. Keep temporary checks out of Git.
