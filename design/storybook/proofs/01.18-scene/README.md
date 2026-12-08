# When should a worker ask instead of guess?

![A worker asks the report owner whether to count West sales of $60 or all regions' sales of $90. The sales ledger shows Ava, West, $20; Ben, East, $30; and Mia, West, $40. The files specify no scope.](01.18-scene.png)

The two people share a desk and look at the same ledger. Both can calculate the alternatives. The report owner still needs to decide which rows belong in the report. The open question, including the amounts, can be edited in the [layered SVG](01.18-scene.svg). The [conversation illustration](01.18-conversation.png) is a single transparent raster layer. The ledger, figures, speech, role labels, shelf, scroll and heading can be positioned separately.

## Evidence and artwork

The [reviewed guide](../../../../book/01-the-worker/01-models-and-reasoning/11-when-should-a-worker-ask-instead-of-guess/README.md) and [research](../../../../book/01-the-worker/01-models-and-reasoning/11-when-should-a-worker-ask-instead-of-guess/research.md) provide the request, rows and unresolved decision. The $50 report supplies no diagnosis. This proof belongs to [work order 238](https://github.com/databiker/the-way-we-build/issues/238).

The source and three original visual references were inspected at revision `6698184d02eaa8a322dad2342916594387fb3e9c`. The reasoning-effort original supplied character style and page identity. The Data Lake original supplied scenic composition. Both were supplied to image generation for the isolated conversation. The Parquet original supplied a reference for the ledger’s reading order.

| Editable assembly input | Exact Git source |
| --- | --- |
| Illustrated worker and owner | Original generated PNG, 3,169,729 bytes, blob `9989e4a0fd1d717d194e5cad2f6e4606b90b85f0`. Two colleagues examine a ledger at a wooden desk. All teaching copy is separately typeset. |
| Corrected background | [Reviewed kit revision](https://github.com/databiker/the-way-we-build/pull/241), blob `8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532`. Full page, original bytes. |
| Curious owl | [Pose and placement](../../variants/curious.md), blob `7ff4a77cf3dcb5c86a064b4897e748e37b073050`. Upper-right kit viewport. |
| Takeaway scroll | `design/storybook/takeaway-scroll.png`, blob `a93457b2da5cecef44a29c88c04cc907f3c2301d`. Standard bottom viewport. |
| Ledger panel | Linked `#panel` symbol from the shared template. Its geometry is identical on the base revision and [component revision 480d0cc](https://github.com/databiker/the-way-we-build/pull/237). |
| Typography | Liberation Serif regular and bold from the kit. |

## Rebuild the preview

From the repository root, materialize the reviewed background if the checkout predates its merge. These commands retrieve the precise dependency from PR 241 into the working tree.

```sh
git fetch origin refs/pull/241/head
git show cc5802a7788ffa17ff582a443189fb0126574284:design/storybook/background-refined.png > design/storybook/background-refined.png
test "$(git hash-object design/storybook/background-refined.png)" = 8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532
```

With the bundled fonts installed, export the SVG from the repository root. The committed preview was rendered using Inkscape 1.4 at 1672 × 941 and inspected at 836 pixels wide.

```sh
proof=design/storybook/proofs/01.18-scene
inkscape "$proof/01.18-scene.svg" --export-filename=/tmp/01.18-scene.png
```
