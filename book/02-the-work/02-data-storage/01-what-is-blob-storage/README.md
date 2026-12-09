# What is blob storage?

**Guide ID:** 02.07

**Status:** Illustrated draft

Leo found the notebook that checks for duplicate customers. How does a storage service keep the file the notebook needs? Take a look at how Azure stores a file called `customers.csv`.

![A storehouse represents one storage account. Inside, the sales container holds two blobs, customers.csv and events.json. The media container holds photo.jpg.](02.07-blob-storage.png)

[Azure Blob Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-introduction#blob-storage-resources) keeps data in the cloud as named objects called **blobs**. The entire customer file is one blob, even if it contains a million customer records. The photo in the next bin is another.

Follow the three arrows down the left side. The building stands for a **storage account**. Its name forms part of the address of everything inside. Each blue bin is a **container** that groups blobs. To find the customer file in this account, choose `sales`, then `customers.csv`.

What if someone also saved a file called `customers.csv` in `media`? The two files would have [different addresses](https://learn.microsoft.com/en-us/rest/api/storageservices/naming-and-referencing-containers--blobs--and-metadata#resource-uri-syntax). After the account address, one would end in `/sales/customers.csv` and the other in `/media/customers.csv`. The filename alone would leave Leo guessing.

The customer file already has rows and columns. **The address tells a program which file to read.** To spot duplicates, the program still needs a rule for deciding when two rows describe the same customer.

[Azure Data Lake Storage](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction) builds on Blob Storage to help teams analyze large collections of files. [What makes a collection a data lake?](../02-what-is-a-data-lake/)

[Topic overview](../README.md) · [Supporting research](research.md)
