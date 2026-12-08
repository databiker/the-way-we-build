# When can activities run in parallel?

**Guide ID:** 06.28

**Status:** Reviewed

You’re arranging Monday’s deliveries in a Microsoft Fabric data pipeline. You need to copy the orders, copy the customer list, and match each order to a customer. Which steps can you start together?

![Two independent copy activities each have a green On success arrow leading to the match. The order and customer record both show customer ID 1027.](06.28-parallel-activities.png)

Look at the circled **1027** on the order. It tells you which customer to look up. If the orders copy finishes while the customer list is still arriving, you have the number, but you can’t yet look up Ava. That’s why the match has two incoming **On success** arrows. It can start once both copies succeed. The copies themselves can start together because neither needs the other’s output and each writes its own file. [How Fabric pipeline connections work](https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-canvas-experience#dependencies-and-connections)

**Read a connection on the Fabric canvas.** In this Microsoft tutorial, a script prepares data for a copy. If `Script1` is still running, can `Copy_xpa` start?

![Fabric canvas showing a green On success arrow from the Script activity named Script1 to the Copy data activity named Copy_xpa.](06.28-fabric-success.png)

Follow the green arrow from left to right. Its **On success** label tells you the copy waits for the script to succeed. Now trace **both** arrows into *Match orders to customers* in the illustration above. That is the name we would give a **Notebook** activity. The arrows control when the notebook starts. Its code reads both deliveries and joins them on customer ID. [Screenshot: Microsoft Learn, stored procedure and copy tutorial](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-preprocess-data-with-stored-procedure-load-into-lakehouse) · [Notebook activity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity)

Before using the same pattern elsewhere, check where each copy writes. If both replace the same file, even running them one after the other can erase the first delivery. Separate destinations protect the two deliveries in this example. The copies can still share a network connection, so running them together may save little time if that connection is already full. [How bandwidth affects Fabric copies](https://learn.microsoft.com/en-us/fabric/data-factory/copy-activity-performance-and-scalability-guide#copy-performance-and-scalability-achievable-using-data-factory-pipelines)

[Topic overview](../README.md) · [Supporting research](research.md)
