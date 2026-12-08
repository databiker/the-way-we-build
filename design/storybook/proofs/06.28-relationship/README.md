# When can activities run in parallel?

*Guide 06.28 · Review candidate*

You’re arranging Monday’s deliveries in a Microsoft Fabric data pipeline. You need to copy the orders, copy the customer list, and match each order to a customer. Which steps can you start together?

![Two independent copies write orders.csv and customers.csv. Each has an On success connection into the Match notebook. The illustrated order and Ava’s customer record both show ID 1027.](preview.jpg)

If the orders copy finishes first, you have customer ID 1027. You still need the customer file to look up Ava. Each arrow tells Fabric when the notebook may start. Once both copies succeed, its code can read the files and match their records by customer ID. The filenames are examples of separate destinations.

**Read a connection on the Fabric canvas.** In the guide’s supporting capture, which activity waits for the script to succeed?

![Fabric’s On success tooltip on the connection from Script1 to Copy_xpa.](../../../../book/02-the-work/06-pipelines-and-orchestration/05-when-can-activities-run-in-parallel/06.28-fabric-success.png)

Microsoft Learn’s Script-to-Copy example supplies one real success connection. The illustration above applies that connection twice. [Published guide and screenshot credit](../../../../book/02-the-work/06-pipelines-and-orchestration/05-when-can-activities-run-in-parallel/README.md) · [Research](../../../../book/02-the-work/06-pipelines-and-orchestration/05-when-can-activities-run-in-parallel/research.md) · [Production brief](../../../../book/02-the-work/06-pipelines-and-orchestration/05-when-can-activities-run-in-parallel/source/brief.md)

## Composition and provenance

The page copy is in [composition.json](composition.json). The [teaching artwork](diagram.svg) defines three independent clipping paths, two dependency paths, file labels and the notebook caption. The illustrated crate, customer ledger and matching records come from the reviewed guide’s illustrated PNG, blob `4297d901bf1697ed19570d612fe7928aa93e5e9d`. The text inside the illustrated objects is part of that source image.

| Input | Revision and use |
| --- | --- |
| Visual originals | At `6698184d02eaa8a322dad2342916594387fb3e9c`, the [reasoning-effort master](../../../references/reasoning-effort-slide.webp) guides typography and framing, the [Parquet page](../../../references/parquet-slide.png) guides the central painted records and the [Data Lake page](../../../references/data-lake-slide.webp) informs the use of scenery. |
| Refined pen and desk | [PR #241](https://github.com/databiker/the-way-we-build/pull/241), commit `cc5802a7788ffa17ff582a443189fb0126574284`, background blob `8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532`. |
| Panels and connectors | [PR #237](https://github.com/databiker/the-way-we-build/pull/237), commit `480d0ccf9e412756024515a79bc47a4434fd762f`. The shared paper symbol frames each activity. Each shared connector and its tip take the green of the capture’s On success connection. |
| Curious owl, scroll and type | The accepted [curious shelf](../../variants/curious.md) asks the opening question from its reviewed viewport. Shelf blob `7ff4a77cf3dcb5c86a064b4897e748e37b073050`. The scroll and bundled Liberation Serif are the standard kit assets. |

## Rebuild

Run from the repository root with Python 3, Inkscape 1.4, ImageMagick 6 and Liberation Serif installed. In a fresh or shallow clone, fetch the two prerequisite revisions first.

```sh
git fetch origin refs/pull/237/head refs/pull/241/head
proof=design/storybook/proofs/06.28-relationship
python3 "$proof/render.py" /tmp/06.28-review.svg
inkscape /tmp/06.28-review.svg --export-filename=/tmp/06.28-full.png
convert /tmp/06.28-full.png -filter Lanczos -resize '836x471!' -strip -sampling-factor 4:4:4 -quality 95 "$proof/preview.jpg"
```

The assembled SVG embeds the guide artwork, kit images and fonts. The preview shows the full sheet at 836 pixels wide.
