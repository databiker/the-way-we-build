# What is a data lake?

**Guide ID:** 02.08

**Status:** Illustrated draft

What do a customer list, a photo and a record of website visits have in common? A team can keep all three in a **data lake**, a shared place to store many kinds of data for analysis as the collection grows.

![Three arrows carry business data, files and media, and events into one lake. Beneath the surface, a table, a picture and other files keep their distinct forms. A warehouse panel shows the focus on prepared data for reports.](02.08-data-lake.webp)

Follow the arrows to the ripples. The table and the photo are still recognizable under the water. The team can [keep each file in its original form](https://www.microsoft.com/en-us/microsoft-fabric/resources/data-101/what-is-a-data-lake) without first deciding how to fit everything into the same set of columns.

In the [Azure example](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction#built-on-azure-blob-storage), each file is still a blob. **Blob storage describes how the files are kept. The lake is the collection the team builds for analysis.**

Suppose Leo finds three rows in `customers.csv` with customer numbers 17, 17 and 42. If each number identifies one customer, he counts two customers. He can save a [cleaned copy](https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion#validate-and-deduplicate-data-in-the-silver-layer) in the lake alongside the original. If someone questions the count, he can go back to all three rows.

The picture mentions lower cost. That depends on how the team uses the files. For example, [Azure can charge less to store a file and more to read it](https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview#online-access-tiers).

**A lake lets you keep the original evidence even after you prepare an answer.** For a monthly report, the team might also want [a warehouse](../03-what-is-a-data-warehouse/) where analysts can query tables organized around recurring business questions.

[Topic overview](../README.md) · [Supporting research](research.md)
