# What is a token?

![A cat introduces three words that use five tokens. Two equal bars compare a 1,000-token budget for the same June deliveries question. The whole report uses 900 and leaves 100. The June section uses 300 and leaves 700.](preview.png)

Candidate for [work order #239](https://github.com/databiker/the-way-we-build/issues/239), part of [#220](https://github.com/databiker/the-way-we-build/issues/220). The illustration keeps the cat as a one-line introduction and puts the two budgets side by side. Behind the numbers, the stack and the single highlighted page show the change in what the reader pastes. Both bars span 600 SVG units. Their blue portions span 540 and 180.

## Editable source and provenance

[Composition](composition.json) holds the copy for the frame. [Comparison drawing](comparison.svg) holds the editable labels, bars, paper sheets and cat placement. The [reviewed guide](../../../../book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md) and its [research](../../../../book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/research.md) supply the definition, illustrative counts and June example. The paper sheets and sleeping cat come from that guide's source at revision `6698184d02eaa8a322dad2342916594387fb3e9c`.

| Input | Git blob | Role |
| --- | --- | --- |
| reasoning-effort-slide.webp | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` | Master character, ink and parchment reference |
| parquet-slide.png | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` | Parallel objects and comparison hierarchy |
| data-lake-slide.webp | `00731137b50f0be68e1a4383d9bcbe93923b9c49` | Edge scenery and balance |
| background-refined.png | `8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532` | Accepted pen correction from PR #241 |
| owl-shelf-curious.png | `7ff4a77cf3dcb5c86a064b4897e748e37b073050` | Reviewed questioning pose from PR #230 |
| takeaway-scroll.png | `a93457b2da5cecef44a29c88c04cc907f3c2301d` | Takeaway frame |
| 01.14-sleeping-cat.png | `a5d89d01888275321b52e5931c09aa03fa5b1693` | Opening example |

The three originals are in [design/references](../../../references) at the guide revision above. The assembly uses the kit's bundled serif faces, panel symbol, shelf viewport and scroll placement. The proof adds no connector between the alternatives.

## Rebuild from the repository root

The builder embeds the two reviewed variants by Git blob ID. Fetch their source history if the checkout does not yet contain the objects. A full fetch of the background PR supplies both.

```sh
git fetch origin refs/pull/241/head
proof=design/storybook/proofs/01.14-comparison
python3 "$proof/build.py" /tmp/token-comparison.svg
inkscape /tmp/token-comparison.svg --export-filename=/tmp/token-comparison.png
convert /tmp/token-comparison.png -filter Lanczos -resize 836x471 /tmp/token-reading.png
```

The full diagram is 1672 × 941. The embedded preview uses Inkscape 1.4 with Liberation Serif installed and ImageMagick 7.1.1-43. The SVG also embeds the font files for browser renderers. Compare decoded pixels when rebuilding the preview because PNG writers can add timestamps.
