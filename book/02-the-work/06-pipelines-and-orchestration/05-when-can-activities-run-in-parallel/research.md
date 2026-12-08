# Research · When can activities run in parallel?

[Guide 06.28](README.md)

**Can the two copies overlap?** Microsoft Fabric pipeline control flow supports concurrent copy activities. Their combined throughput can be limited by source or destination I/O and network bandwidth. This is activity-level concurrency. Parallel threads within a single copy are a separate setting. Verified December 7, 2026. [Microsoft Learn, Copy activity performance and scalability guide, “Copy performance and scalability achievable using Data Factory pipelines”](https://learn.microsoft.com/en-us/fabric/data-factory/copy-activity-performance-and-scalability-guide#copy-performance-and-scalability-achievable-using-data-factory-pipelines)

**Will both deliveries survive?** The worked example assumes each input is complete and each copy replaces its entire destination file. Two successful replacements in sequence leave only the second delivery. Overlapping replacements cannot be relied on to preserve both. This is reasoning from the stated write operation, with no assumption about connector-specific locking or which concurrent writer wins. The downstream match consumes both datasets and therefore requires both deliveries to succeed. No pipeline benchmark or connector test is implied.
