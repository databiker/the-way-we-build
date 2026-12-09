# Research · What is blob storage?

[Guide 02.07](README.md)

## Evidence

Checked Microsoft’s Azure documentation on 2026-12-09.

- [Introduction to Azure Blob Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-introduction) (2026-05-15), “About Blob Storage” and “Blob Storage resources”. The service stores large volumes of text and binary data. An account supplies the base address, a container groups blobs and each blob holds data. See the example URI under “Blobs”. The pictured files illustrate this model, without implying that all blobs are documents.
- [Naming and Referencing Containers, Blobs, and Metadata](https://learn.microsoft.com/en-us/rest/api/storageservices/naming-and-referencing-containers--blobs--and-metadata) (Azure Storage REST API, 2023-10-10), “Resource Names” and “Resource URI Syntax”. Names are unique within a container. The same name in a second container identifies another object. We show the part after the account endpoint for ordinary named containers. These are illustrative paths, not access credentials.
- [Azure Data Lake Storage overview](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction) (2026-07-03), “Built on Azure Blob Storage” and “Hierarchical directory structure”. Azure adds capabilities for analytics on this storage foundation. The picture describes Azure resources and makes no claim that a Fabric workspace maps to a storage account.

A file can already contain structured records when stored. The revised scroll assigns duplicate detection to a program. This is an example of an analytical task, separate from storing the blob.

## Shared evidence

- [Enter the Fabric world](../../01-fabric-ecosystem/01-what-is-microsoft-fabric/research.md)
