# What is a key?

**Guide ID:** 02.22

**Status:** Illustrated draft

Sam Lee wants to return order 42. You look up the name and find two customers. Whose account should get the refund?

![An open ledger shows orders 41 and 42. Both customer IDs read 07, and both arrows end at the single customer row for 07. Customers 07 and 12 are both named Sam Lee.](02.22-key.png)

Follow the lower arrow. Order 42 belongs to customer `07`. Now follow the upper arrow. The same customer placed order 41, too.

A **key** is a column or group of columns used to identify a row or refer to one. Customer ID does both jobs in this ledger.

On the **Customers** page, the shop gives every customer a different ID. That makes Customer ID a [candidate key](https://www.ibm.com/think/topics/entity-relationship-diagram). It identifies each row without any extra columns. A candidate can span several columns if you need all of them. Here you can leave out Name.

A table can have several candidates. The one you choose is the [primary key](https://www.postgresql.org/docs/19/ddl-constraints.html#DDL-CONSTRAINTS-PRIMARY-KEYS). The shop chose Customer ID, so every customer row must have one and no two rows can share it.

On the **Orders** page, Customer ID is a [foreign key](https://www.postgresql.org/docs/19/ddl-constraints.html#DDL-CONSTRAINTS-FK). It points back to the customer. The order numbers tell the two purchases apart.

## Would you trust the match?

Check the customer list for missing or repeated IDs. Then check that each order finds exactly one customer, as this shop requires. If order 42 had no ID or showed `09`, you’d have no match. If both Sams had ID `07`, you’d have two. Either way, pause the refund.

In [Fabric Warehouse](https://learn.microsoft.com/en-us/fabric/data-warehouse/table-constraints#table-constraints), primary and foreign keys are declared `NOT ENFORCED`. You still need to check the data.

**Seeing `07` twice is fine in Orders and a problem in Customers.** Before calling a repeat a mistake, ask [what one row represents](../06-what-does-one-row-represent/).

[Topic overview](../README.md) · [Supporting research](research.md)
