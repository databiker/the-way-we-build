# When can activities run in parallel?

**Guide ID:** 06.28

**Status:** Reviewed

![Two clerks can copy orders and customers into separate files at the same time. If both replace Today.csv, one delivery can erase the other.](06.28-parallel-activities.png)

Monday’s orders and customers have both arrived. Each copy activity reads its own delivery and writes its own file. Either copy can finish first. An activity that matches each order to a customer, though, needs both files. Let the copies run together and have the match wait for both to succeed.

Now trace the two deliveries on the right. If the orders copy replaces `Today.csv` and the customers copy then replaces it again, only the customers remain. Scheduling the writes one after the other still loses the orders. Give each delivery its own destination so the match can read both.

Even independent copies can compete for bandwidth. If one copy already fills the connection, starting the second can make both take longer. [Microsoft Learn’s copy performance guide](https://learn.microsoft.com/en-us/fabric/data-factory/copy-activity-performance-and-scalability-guide#copy-performance-and-scalability-achievable-using-data-factory-pipelines)

**Before running two activities together, ask what each one needs, what it changes and which resources they share.**

[Topic overview](../README.md) · [Supporting research](research.md)
