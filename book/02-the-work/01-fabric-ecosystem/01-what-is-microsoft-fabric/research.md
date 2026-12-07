# Research · What is Microsoft Fabric?

[Guide 02.01](README.md)

## Research · Enter the Fabric world

Verified 2026-12-05 against Microsoft's current Fabric web documentation. These are operational claims about Fabric as a service, not a pinned tenant build. Read the passages below; no live Fabric tenant was used. The named practice environment and item jobs are fictional teaching inputs.

## 02.01 · What is Microsoft Fabric?

- **Platform and activities.** Microsoft, [What is Microsoft Fabric?](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview), introduction and “Components of Microsoft Fabric”: integrates ingestion, preparation, analysis and reporting; delivered as a service with OneLake. Supports the platform explanation and the example's pipeline, notebook and report roles. Limit: item names and jobs do not demonstrate a working data flow. Do not imply GitHub Copilot gains Fabric access from the previous local exercise.

## 02.02 · What is a workspace?

[Guide-specific findings](../04-what-is-a-workspace/research.md)

## 02.03 · What is OneLake?

[Guide-specific findings](../../02-data-storage/05-what-is-onelake/research.md)

## 02.07–02.08 · Data foundations guide pilot

**Evidence checked 2026-12-06.** [Blob Storage overview](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-overview) supports the cloud object-storage definition; [Blob Storage data resources](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-object-model) establishes the account → container → named blob relationship; [Azure Data Lake Storage overview](https://learn.microsoft.com/en-us/azure/storage/data-lake-storage/) establishes the analytics capabilities built on Blob Storage and the ability to retain data in raw/native formats.

**Oracle:** the author's supplied [Data Lake image](../../../../design/references/data-lake-slide.webp), preserved unchanged in the [canonical oracle set](../../../../docs/visual-guide.md#canonical-oracle-set). It establishes the scenic-metaphor visual acceptance target, not an independent technical authority. The original reasoning-effort guide governs master style, and the revised Parquet guide governs clean technical comparisons. The wording “stores everything” and the emphasis on raw data should not imply that a lake must contain every source or cannot contain prepared data. The canonical copy preserves this distinction.

**Historical candidate brief (02.07 pilot):** explain Azure Blob Storage before the data lake. Use the oracle's visual language and a woodland storehouse as the teaching image: one account contains labeled containers, each containing named blobs. Include the concise definition, flexible/scalable/addressable traits, the connection to Azure Data Lake Storage, and a one-sentence takeaway from the canonical guide. No character, implementation exercise or extra architecture detail is needed. Generate a single widescreen illustrated guide with an integrated visual and readable copy; use the oracle as the visual reference, not a rigid layout template.

**First-pass review (conversation prototype, not an independent factory run):** `02.07-blob-storage.png` resembles the oracle in illustration style, hierarchy of typography, density, support panels and takeaway. Its shelves, however, show the files below the containers rather than visibly inside them; this makes the key account/container/blob containment relationship ambiguous. Revise the illustration so the objects clearly belong to their named containers before treating it as accepted. Preserve the original candidate and fixed oracle set for comparison. The prototype is a flattened raster image; canonical text remains editable in the manuscript. The initial candidate is retained in PR history. Independent review and fresh-run repeatability are pending.

**Revised guide review (2026-12-06):** The rendered replacement depicts the account as a single storehouse enclosing two open containers. The sales container holds `customers.csv` and `events.json`; media holds `photo.jpg`. Each callout points to its intended level. Labels are legible at full slide size and the definition, key traits, analytics connection and takeaway agree with the canonical text and Microsoft evidence above. Compared with the three fixed oracles, the warm parchment, serif typography, restrained blue accents, woodland scene, support panels and scroll remain recognizable; the composition is more tightly filled than the original Data Lake oracle. The publication PNG is a pixel-identical lossless export of the new generated image, not an original-byte copy (see PR #42). This is a same-session review, not evidence of independent or unattended fresh-run acceptance.

## Exercise and alignment limits

- The paper route has complete fictional inputs and expected matches. It checks concept recognition, not live navigation or data access. The live route requires a training organizer to supply an existing workspace and lakehouse with appropriate access. Neither route has been run in a Fabric tenant for this draft.
- The current guides explain Fabric as an integrated analytics platform, workspaces as item organization and collaboration boundaries, capacity as shared compute resources, and OneLake as shared organizational storage. The earlier town, building and power-supply comparisons are historical examples, not current drafting requirements; they do not establish deployment topology or authorization.
- Evidence supports the existing 02.01–02.03 brief without changing its scope. The preceding local test's evidence habit carries into locating real items; 02.04–02.06 retain lakehouse/table/shortcut mechanics. No dependent brief or reviewed manuscript requires alteration.
