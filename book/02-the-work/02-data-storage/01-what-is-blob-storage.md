# What is blob storage?

**Guide ID:** 02.07

**Status:** Draft manuscript

**Cloud object storage for storing and retrieving large amounts of data.**

![Blob storage guide: a woodland storehouse represents the storage account; the sales and media containers visibly hold their named file blobs.](assets/02.07-blob-storage.png)

In Azure Blob Storage, the storage account provides the namespace, containers organize blobs, and a blob is a named object, such as `customers.csv`, `events.json` or `photo.jpg`.

- **Flexible:** Stores many kinds of files.
- **Scalable:** Handles large volumes of data.
- **Addressable:** Each blob has a name within a container.

Azure Data Lake Storage builds on Blob Storage, adding capabilities designed for analytics.

**Key takeaway:** Blob storage holds the data. Other tools give it structure and meaning.

[Azure Blob Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-overview) · [Storage account, container and blob](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-object-model) · [Azure Data Lake Storage](https://learn.microsoft.com/en-us/azure/storage/data-lake-storage/)

[Topic overview](README.md) · [Supporting research](../01-fabric-ecosystem/research/02.01-enter-the-fabric-world.md)
