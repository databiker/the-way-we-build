# Research · What is a data type?

[Guide 02.21](README.md) · Microsoft Learn, Power Query and M, checked 2026-12-09.

- **Values and operations.** Microsoft, [Data types in Power Query](https://learn.microsoft.com/en-us/power-query/data-types), opening paragraphs and Text, Whole number and Date rows, describes column types and transformations. [Number.FromText](https://learn.microsoft.com/en-us/powerquery-m/number-fromtext), About and Example 1 (2025-09-16), converts numeric text to a number. The strings 01022026 and 1022026 have the same decimal magnitude. Keeping exact codes as text is our recommendation.
- **Date interpretation.** Microsoft, [Date.FromText](https://learn.microsoft.com/en-us/powerquery-m/date-fromtext), About, Format and Culture, and Example 2 (2025-09-16). The supplied order determines which digits describe a month. The illustration assumes a Gregorian calendar and explicit ddMMyyyy. MMddyyyy gives 2 January instead. Neither convention makes 31 February valid.
- **Missing input.** Microsoft, [M language specification, Values](https://learn.microsoft.com/en-us/powerquery-m/m-spec-values#null), Null and Number. Null represents absence or uncertainty. Keeping invalid entries separate is a proposed check.

The three readings are worked alternatives for different columns. They make no prediction about automatic import detection and were not run in Fabric.
