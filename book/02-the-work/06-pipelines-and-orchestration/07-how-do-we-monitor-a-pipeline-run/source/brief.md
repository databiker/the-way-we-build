# Illustration brief · 06.30

**Assigned question.** How do we monitor a pipeline run?

**Answer from research.** Locate the intended execution, open its details, inspect activity status and duration, then open Input, Output or failure evidence. Check delivered data separately. [Evidence](../research.md)

**Illustrated explanation.** Three richly painted storybook panels follow one execution into its activities and evidence. Keep the main image fully illustrated from the original master and Parquet references. Genuine screenshots belong below the illustration in the Markdown guide.

**Exact teaching content.** Title: “How do we monitor a pipeline run?” Series: “Microsoft Fabric · Pipelines”. Subtitle: “Follow one execution to the step that needs attention.” Panel 1, “Find the run”: painted run records, “Run 241 · 08:00” with green “Succeeded”, and selected “Run 242 · 09:00” with red “Failed”. Highlight the selected attempt and link it to panel 2. Panel 2, “Inspect activities”: heading “Run 242”; a painted Copy data card, “Succeeded · 12 s”, with an “On success” arrow down to a Notebook card, “Failed · 4 s”. Highlight the failed Notebook and link it to panel 3. Panel 3, “Read the evidence”: a magnifying glass over a painted error record headed “Notebook · Run 242”, “Error”, “Access denied”; nearby supporting slips labeled “Input” and “Output”. Small text: “Open the failed activity's error.” Takeaway: “Find the run, locate the step, inspect its evidence.” Caption: “Illustrated example · not a Fabric screenshot”. These are synthetic labels, times and diagnostic text, not a recorded run or exact product messages.

**Style.** Match the master oracle's warm restrained parchment, dark serif headings, ink-blue explanation, painterly teaching objects, panel framing, open space, upper-right owl/books/lantern, ivy edges, lower-left desk and distant landscape. Use the Parquet oracle for central teaching clarity. No screenshot collage, flat dashboard, generated interface chrome or ornate metaphor. Characters are optional. The run, activities and error evidence must be visually connected and recognizable at 830 px width.

**Capture provenance.** All three originals come from Microsoft Learn / MicrosoftDocs/fabric-docs [revision `527e037`](https://github.com/MicrosoftDocs/fabric-docs/tree/527e037de260ca98d321fb8574013c4496fda5f6/docs/data-factory/media/monitor-pipeline-runs):

| Published original | Documentation filename | Visible evidence |
| --- | --- | --- |
| `../06.30-fabric-run-history.png` | `view-recent-pipeline-runs.png` | First_Pipeline executions, start times and Go to Monitor. |
| `../06.30-fabric-run-details.png` | `view-recent-run-additional-details.png` | Copy data1 status, 17-second duration, Input/Output icons, run-ID pane. |
| `../06.30-fabric-copy-details.png` | `performance-details.png` | Copy metrics, including 69,557 rows read/written. |

These are separate documentation examples, identified beside the supporting captures. No same-run lineage with the illustration is claimed. Original PNG bytes are retained beside the guide. The guide distinguishes legacy and preview navigation. Keep the run-detail screenshot inline below the illustration, with the run-history and Copy details captures available as linked supporting context.

**Production.** Built-in image generation using the actual master and Parquet originals at oracle revision `01bfe533eb07423b141ec137c6ae19d766615872`. Preserve the generated PNG's exact bytes at `../06.30-monitor-pipeline-run.png`. The flattened illustration has no editable layers; this brief and canonical Markdown retain the exact teaching content. Remove superseded screenshot-assembly inputs, which no longer reproduce the publication. Record exact candidate acceptance in PR #173.
