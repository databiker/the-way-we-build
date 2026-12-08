# Illustration brief · 06.28

**Reader’s situation.** You are arranging Monday’s deliveries in a Microsoft Fabric data pipeline. Orders and customers have arrived. Each copy reads its own source and writes a separate destination. Which activities can start together, and when can you match orders to customers?

**What the evidence lets you decide.** Fabric can run independent copies concurrently. A success dependency lets one activity wait for another. Give the match two incoming success connections because it needs both copied datasets. Either copy may finish first. [Research](../research.md)

**Picture.** Generate a complete storybook page using the master and Parquet oracles. Name Microsoft Fabric on the page. Draw two independent activity cards on the left, each connected to the single match activity on the right. Give each card a recognizable painted object. Mark each arrow “On success”. Make the arrows distinguishable and point both toward the match. The scroll should answer the reader’s question. Keep shared bandwidth and overwriting a destination for the supporting text.

**Product capture.** Teach the reader to trace a real On success connection. The full worked example would show two independent Copy data activities feeding a Notebook named Match orders to customers. The published detail shows one genuine connection in Microsoft’s Script-to-Copy example. Original PNG reproduced unchanged from [MicrosoftDocs/fabric-docs, revision 527e037](https://github.com/MicrosoftDocs/fabric-docs/blob/527e037de260ca98d321fb8574013c4496fda5f6/docs/data-factory/media/tutorial-pre-process-data-with-stored-procedure-load-into-lakehouse/connect-pipeline-activities.png). Keep Script1, Copy_xpa and the On success tooltip visible together.
