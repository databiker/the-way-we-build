# Research · What is JSON?

[Guide 02.13](README.md)

## Evidence

Checked 2026-12-09.

- T. Bray, ed., IETF, [The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html#section-1), RFC 8259, STD 90, December 2017, §§1–5 and 7. JSON represents data as text. Objects group names with values. The names are strings and should be unique *within each object*. The same name in separate objects poses no such conflict. A value may itself be an object or an ordered array of values. The braces, brackets, colons and commas carry structure. Object member order and indentation do not establish which fields belong together.
- Microsoft Learn, Power Query M, [Table.ExpandListColumn](https://learn.microsoft.com/en-us/powerquery-m/table-expandlistcolumn#about), updated 2025-09-16, About and Examples 1–2, and [Table.ExpandRecordColumn](https://learn.microsoft.com/en-us/powerquery-m/table-expandrecordcolumn#about), updated 2026-09-11, About and Example. These operations illustrate one way to build this grid from a row containing a list of box records. Expanding the list repeats the other columns for each item. Expanding the records can give their fields distinct column names. JSON itself prescribes neither this layout nor the shop’s meaning of `id`. No Power Query run is claimed.
- Local check with Python 3.12.16. Joined the seven text elements in `order-json` from the [diagram](source/02.13-diagram.svg) and parsed them with `json.loads`, checking names for uniqueness within each object. The rows derived from the parent ID and each box’s ID and weight matched all six cells of `box-rows`. Reversing the array changed the second box ID from 67 to 81. The only 5 kg box remained 67. The box IDs and weights are fictional details for order 42 from the [CSV example](../07-what-is-a-csv-file/). Weight alone would be ambiguous if both boxes weighed 5 kg.
