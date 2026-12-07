# What is a configuration file?

**Guide ID:** 06.04

**Status:** Illustrated draft

![January and February settings send different CSV files through the same loading steps to separate monthly tables.](06.04-configuration.png)

February’s customer data has arrived. The program already knows how to read a file, clean its records and write them to a table. How does it know which file to open this time?

A **configuration file** stores settings a program reads. Open [February’s settings](../practice/02-make-the-implementation-reusable/february.json). The value beside `source` tells the program to read `february.csv`. The value beside `target` tells it where to put the result. You can predict where February’s records will go before you run any code.

Compare [January’s settings](../practice/02-make-the-implementation-reusable/january.json). Each month has its own table because the program replaces the entire target with that delivery’s records. February can run again and January’s table stays intact.

[Topic overview](../README.md) · [Supporting research](research.md)
