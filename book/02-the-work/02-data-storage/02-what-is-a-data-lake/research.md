# Research · What is a data lake?

[Guide 02.08](README.md)

## Evidence

Checked 2026-12-09. These findings support the existing scope and qualify the original illustration.

- Microsoft, [What is a data lake?](https://www.microsoft.com/en-us/microsoft-fabric/resources/data-101/what-is-a-data-lake), “Data lake overview,” “How data lakes work” and “Data lakes vs. data warehouses.” A lake can retain varied inputs at scale before a team decides how to interpret them together. Warehouses emphasize modeled data for repeatable reporting. Both can serve the same organization.
- Microsoft Learn, [Introduction to Azure Data Lake Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction), updated 2026-07-03, “What is a data lake?” and “Built on Azure Blob Storage.” In this Azure implementation the stored objects remain blobs. A lake describes how a collection serves analysis. Other implementations need not use Azure.
- Microsoft Learn, [What is the medallion lakehouse architecture?](https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion), updated 2026-11-19, “Example medallion architecture” and “Validate and deduplicate data in the silver layer.” This Azure Databricks example retains originals and builds cleaned records separately. It illustrates a possible design. The customer rule in the guide is our example, and storage alone performs no such check.
- Microsoft Learn, [Access tiers for blob data](https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview), updated 2026-06-15, “Online access tiers” and “Pricing and billing.” Lower capacity charges can come with higher read charges. The picture's cost comparison cannot predict a workload's bill.

## Shared evidence

- [Enter the Fabric world](../../01-fabric-ecosystem/01-what-is-microsoft-fabric/research.md)
