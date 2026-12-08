# Can a one-sentence work order carry the relationship?

> Show how agentic systems engineering builds a shared environment for data, semantic, and application workshops, and how domain stewards define good work in each.

## Complete teaching infographic

![Three domain workshops define different checks using the same engineering environment.](infographic/infographic.png)

The one-sentence work order above was passed verbatim to a fresh producer. The skill supplies the infographic format, hierarchy and review method. The producer selected a shared structure labeled with tools, permissions and test runs. Each steward supplied a different example of a quality check within that structure.

An independent reviewer read the full page at 836 pixels wide before seeing the intent. They identified who builds the shared environment, who chooses the checks, and all three examples. They also caught ambiguous units in the first semantic example. The revised page uses a local definition of fulfillment with two cases: shipped passes, packed fails. The reviewer inspected the revised page at the same size and accepted it. The production test used one work order and one traced correction.

[First original](infographic/first.png) · [Exact production prompt](infographic/prompt.txt) · [Exact correction prompt](infographic/revision-prompt.txt). Production used the master, Parquet and Data Lake originals listed below in that order. The correction used the first original followed by the same three references. Final original PNG blob: `06c3a9b23110b4f4290f5612cfb40bbb88b4ed34`.

## Earlier picture-only experiment

![Three domain workshops sit on a common engineered support. A human at each station stamps an example above an agent’s work surface.](revised.png)

**Result: partial picture-only pass.** Two independent readers recognized a common structure maintained by one person across three workshops. The revision made local human judgment visible. Its stamp can mean approval of an output; readers needed the explanatory words to identify the person as the author of the local standard. Retain the full page as a captioned concept proof. This run does not establish repeatability.

## What the two readers actually saw

| Trial | Reading before the work order was disclosed | Full-page review |
| --- | --- | --- |
| [Fresh generation](illustration.png) · [blind stimulus](blind-review.jpg) | One person maintained the continuous bench. People and robots collaborated on records, meaning and software. Checkmarks signaled success; the stations could be successive steps. | The engineering name on the blueprint and the footer supplied the builder’s discipline and responsibility for standards. The reader found the watercolor, parchment, serif title and owl consistent with the originals. |
| [Revision](revised.png) · [blind stimulus](revised-blind.jpg) | A mechanic tended the common platform. People stamped the right-hand examples at three distinct stations. The reader interpreted the action as applying or approving a change. | Accepted as a captioned teaching proof. The reader attributed the distinction between approval and standard-setting to the local-standard labels and footer. The examples were harder to interpret than the originals’ highlighted columns and graduated gauges. |

The work order supplied no layout. A producer with no inherited conversation chose whole-page generation and composed its own scene. For the first trial it saw only the approved originals. For the revision it received the first blind finding and its own previous image. It chose the three arches and stamp comparison. A second fresh reader assessed the revision before seeing the work order, full page or first reader’s findings. Both readers received only neutral filenames for their first look. The blind views are 836-pixel-wide review derivatives with the title, footer and explanatory labels removed or covered; domain names remain visible.

## Production inputs

Workflow revision: `b77a408fb4024c226da89c4e1388a1175e2e90ef`. The three image inputs in order were [master identity](../../../../references/reasoning-effort-slide.webp) (`2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8`), [scenic](../../../../references/data-lake-slide.webp) (`00731137b50f0be68e1a4383d9bcbe93923b9c49`), and [technical](../../../../references/parquet-slide.png) (`a512c26c7518fee1c7e415d1de3057bd8b8a3268`). The [first generation prompt](generation-prompt.txt) records the producer’s layout decisions verbatim. The [revision prompt](revision-prompt.txt) used those same inputs plus the first original PNG (`34038bd0ff19b5a931f634a291bd67ae74a6d461`). Revised original PNG: `9c3a52c18e8354ea323b470e2d0cb90a3b6c4e0e`.
