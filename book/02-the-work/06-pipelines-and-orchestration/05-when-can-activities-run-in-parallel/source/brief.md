# Illustration brief · 06.28

**Reader’s situation.** You are arranging Monday’s deliveries in a Microsoft Fabric data pipeline. Orders and customers have arrived. Each copy reads its own source and writes a separate destination. Which activities can start together, and when can you match orders to customers?

**What the evidence lets you decide.** Fabric can run independent copies concurrently. A success dependency lets one activity wait for another. Give the match two incoming success connections because it needs both copied datasets. Either copy may finish first. [Research](../research.md)

**Picture.** Generate a complete storybook page using the master and Parquet oracles. Name Microsoft Fabric on the page. Draw two independent activity cards on the left, each connected to the single match activity on the right. Give each card a recognizable painted object. Mark each arrow “On success”. Make the arrows distinguishable and point both toward the match. The scroll should answer the reader’s question. Keep shared bandwidth and overwriting a destination for the supporting text.
