# Research · What is a CSV file?

[Guide 02.12](README.md)

## Evidence

Checked 2026-12-09.

- Y. Shafranovich, [Common Format and MIME Type for Comma-Separated Values (CSV) Files](https://www.rfc-editor.org/rfc/rfc4180.html#section-2), RFC 4180, October 2005, §§2–3. The optional header names fields. Commas separate fields and line breaks separate records. A double-quoted field can contain both. This informational RFC describes a common convention. Implementations vary.
- Microsoft Learn, [Csv.Document](https://learn.microsoft.com/en-us/powerquery-m/csv-document#about), updated 2026-08-15, About, `Delimiter` and `QuoteStyle`, and Example 1. Power Query’s default `QuoteStyle.Csv` preserves a quoted line break. `QuoteStyle.None` ends the row there. Treating the first row as headings is a separate choice. These are settings of this function. Other readers can differ.
- Microsoft Learn, [Navigate the Lakehouse explorer](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer), updated 2026-11-09, Tables and Files → File preview. Fabric can display a CSV under Files as rows and columns. A registered Delta table appears under Tables. The illustrated grid shows how a CSV reader interprets the example. It makes no claim about multiline display in a particular Fabric preview. No tenant was used.
- Local check, Python 3.12.16. Read the four text elements in `csv-lines` from the [diagram](source/02.12-diagram.svg), joining them with CRLF. `csv.DictReader` in strict mode returned two records and three fields per record. The label for 42 contained the comma and CRLF. Every displayed value matched the grid. Replacing the embedded CRLF with a space shortened the file to three lines while preserving both order numbers and box counts. The labels and box counts are invented for the [June orders](../06-what-does-one-row-represent/).
