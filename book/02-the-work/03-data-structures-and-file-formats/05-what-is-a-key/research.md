# Research · What is a key?

[Guide 02.22](README.md)

## Evidence

Checked 9 December 2026.

- **Which columns qualify?** IBM, [What is an entity relationship diagram?](https://www.ibm.com/think/topics/entity-relationship-diagram), “Key attributes,” distinguishes a candidate key from a larger set that includes redundant columns. A primary key is the chosen candidate. The name example illustrates why a name can be ambiguous. The shop’s ID assignment rule is a premise of our example. Two distinct values in a sample cannot establish a lasting rule.
- **What must match?** PostgreSQL Global Development Group, [PostgreSQL 19, §5.5.4–5, Primary Keys and Foreign Keys](https://www.postgresql.org/docs/19/ddl-constraints.html#DDL-CONSTRAINTS-PRIMARY-KEYS), especially the products and orders example and the discussion of nulls. A primary key comprises one or more columns, unique together and individually non-null. A foreign key references a unique target. Several orders can reference one customer. A missing reference can be allowed, so this shop explicitly requires a customer on every order.
- **Does the declaration check the data?** Microsoft Learn, [Primary keys, foreign keys, and unique keys in Warehouse in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/data-warehouse/table-constraints#table-constraints), “Table constraints” and “Examples,” updated 9 September 2026. Warehouse and the SQL analytics endpoint support primary and foreign keys only as `NOT ENFORCED`. Check for duplicate identifiers and unmatched references independently. A column’s separate `NOT NULL` rule is a different matter. This conclusion does not cover every Fabric engine.

The records are synthetic. Counting matches is a worked check on the picture. No live warehouse or product interface is needed.
