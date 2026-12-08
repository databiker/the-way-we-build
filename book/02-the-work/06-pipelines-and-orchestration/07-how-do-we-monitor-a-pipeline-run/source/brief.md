# Illustration brief · 06.30

**Assigned question.** How do we monitor a pipeline run?

**Answer from research.** Locate the intended execution, open its details, inspect activity status and duration, then open Input, Output or failure evidence. Check delivered data separately. [Evidence](../research.md)

**Form.** A product walkthrough using genuine interface captures. The central picture should let a reader follow the monitoring task. No separate business scenario is needed.

**Composition.** Three numbered rows: find the run by pipeline/start time; inspect activity status and duration; open evidence. Use enlarged, clipped viewports onto unchanged captures: pipeline name/start time, activity name/status, duration, then Input/Output. Omit nonessential columns; keep these fields readable at 830 px page width. Link the full Copy metrics capture from the prose. Keep labels editable in `06.30-diagram.svg`; `06.30-composition.json` supplies the title, subtitle and takeaway to the existing storybook assembler. Reuse the stored background, owl and scroll unchanged. Explain the conditional failure path in copy without inventing a failure control or altering a successful status.

**Capture provenance.** All three originals come from Microsoft Learn / MicrosoftDocs/fabric-docs [revision `527e037`](https://github.com/MicrosoftDocs/fabric-docs/tree/527e037de260ca98d321fb8574013c4496fda5f6/docs/data-factory/media/monitor-pipeline-runs):

| Published original | Documentation filename | Visible evidence |
| --- | --- | --- |
| `../06.30-fabric-run-history.png` | `view-recent-pipeline-runs.png` | First_Pipeline executions, start times and Go to Monitor. |
| `../06.30-fabric-run-details.png` | `view-recent-run-additional-details.png` | Copy data1 status, 17-second duration, Input/Output icons, run-ID pane. |
| `../06.30-fabric-copy-details.png` | `performance-details.png` | Copy metrics, including 69,557 rows read/written. |

These are separate documentation examples, explicitly labeled in the picture and guide. No same-run lineage or failure screenshot is claimed. Original PNG bytes are retained at the guide level and linked for full context; only SVG viewports crop their display. The guide distinguishes legacy and preview navigation.

**Production.** `python3 scripts/assemble_guide.py <composition> --out <temporary.svg>`; render that assembled SVG with CairoSVG 2.9.1 to `../06.30-monitor-pipeline-run.png`. The PNG is a publication export, not an original generated image. Preserve source-capture and shared-kit bytes. Compare the final result with all three approved oracles at `01bfe533eb07423b141ec137c6ae19d766615872` and record exact candidate acceptance in PR #173. This supersedes the earlier generated February diagnosis.
