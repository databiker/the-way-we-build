# Research · What is Microsoft Fabric?

[Guide 02.01](README.md)

## Evidence for 02.01

Checked 2026-12-09 against Microsoft’s Fabric service documentation. No tenant was used.

- Microsoft, [What is Microsoft Fabric?](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview) (updated 2026-03-31), introduction, “Capabilities of Fabric” and “Microsoft Fabric architecture”. The cloud service combines data movement, transformation, analysis and reporting over shared storage and compute. This supports the platform explanation and shared blue card. It does not imply that every tool automatically sees every record.
- Microsoft, [Microsoft Fabric terminology](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-terminology) (updated 2026-07-08), “Item”, “Lakehouse”, “Notebook”, “Pipeline”, “Semantic model” and “Power BI”. A pipeline can coordinate copying, a lakehouse holds tables and files, notebooks run analysis code and Power BI reports visualize results. The workbench compares roles. A report uses a semantic model, so no direct notebook-to-report connection is drawn.

The four names, duplicate and chart are teaching examples. The reader can identify places to investigate without an account. No count, executed connection or access is asserted. The optional live inspection belongs with [workspace navigation](../04-what-is-a-workspace/README.md) and [finding an item](../05-what-is-a-fabric-item/README.md). The revised opening keeps the earlier local verification habit and the practice names, and introduces the tenant next. No downstream name or scope change is required.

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
