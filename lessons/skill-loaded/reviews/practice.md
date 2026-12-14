# Practitioner review · 14 December 2026

I checked the [draft](../documentation.md) against the [public sources](../research.md) using the GitHub Technical Content Evaluator §§2 and 6. The skill’s Tools table and Learn’s developer reference agree on `microsoft_docs_search`. The table covers method and class lookups. It gives no specific instruction to search for `%run`. The draft uses command names as labels and gives no executable sample.

**Prediction.** On the same [Fabric page](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook#reference-run-a-notebook), changing the find text from `%run` to “Reference run a Notebook” should distinguish the passage supporting variable access from a match about scripts.

**Observation.** Both searches surfaced the notebook passage. The command also matched “Reference run a script,” which describes running Python or SQL files. The notebook section states that the calling notebook can use variables defined in the referenced notebook. The nearby note limits notebook references to the same workspace.

**Correction.** Add “in the same workspace” to the notebook example. Ask the reader to check which operation the passage describes before accepting it as evidence.

**Limit.** I searched the public page. This cannot recover the original search result, show why Copilot searched, or establish which value any run used.
