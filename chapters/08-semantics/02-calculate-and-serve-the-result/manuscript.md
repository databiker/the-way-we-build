# Calculate and serve the result

**Status:** Draft manuscript

The dictionary's meaning stays fixed while the leader changes the month and region.

### 08.04 · Measures and DAX

A **measure** calculates in the current filter context. Add these explicit measures to CustomerMonth using New measure:

```dax
Eligible Customers = COALESCE(SUM(CustomerMonth[eligible]), 0)
Lost Customers = COALESCE(SUM(CustomerMonth[lost]), 0)
Churn Rate = DIVIDE([Lost Customers], [Eligible Customers])
```

SUM adds the selected flags. COALESCE makes a missing sum display as zero. DIVIDE without an alternate returns blank for a zero denominator. [Microsoft: DIVIDE](https://learn.microsoft.com/en-us/dax/divide-function-dax) · [COALESCE](https://learn.microsoft.com/en-us/dax/coalesce-function-dax)

Format Churn Rate as a percentage with two decimals; keep the numeric measure intact. Add a matrix with Month[month] and Customer[region], plus all three measures. Compare February total 3/2/66.67%, West 2/1/50%, East 1/1/100%. Compare the unrounded result to the independent answers.csv with absolute tolerance 1e-9. January and March have zero eligible/lost and blank rate. Ensure the empty March dimension is shown; an omitted row is different from a verified blank result.

Use DAX query view for an independent explicit slice:

```dax
EVALUATE
CALCULATETABLE(
    ROW("Eligible", [Eligible Customers],
        "Lost", [Lost Customers], "Rate", [Churn Rate]),
    Month[month] = "2026-02",
    Customer[region] = "WEST"
)
```

Expect 2, 1, 0.5. Remove the region filter for the total, change it to EAST for 1,1,1, and change month to 2026-03 for 0,0,blank. Record exact queries and results. A card that looks plausible cannot substitute for this comparison.

For the connected route, use a disposable duplicate lakehouse/model and set the product notebook's corrected parameter false; publish and refresh that duplicate model, then restore corrected true, republish the product and refresh. Keep the shared checked target unchanged. For the local model rehearsal, rerun Chapter 7's product.py command with `--uncorrected --out /tmp/churn-product-before` (use an equivalent new writable path on Windows). It checks the separately authored gold_uncorrected_expected.csv before exporting. Import that directory's gold.csv into a separate disposable model copy with identical schema and relationships; February total becomes 2/1/0.5. Restore corrected exports, refresh and expect 3/2/two-thirds again. Preserve both captures and the unchanged measure definitions.

### 08.05 · What is Direct Lake?

The librarian has another way to reach a supported ledger. **Direct Lake** loads Delta-backed OneLake data for semantic analysis without a conventional Import copy. Its actual framing, access and limitations depend on the configured Direct Lake path. It still uses memory and is not a guarantee of instant visibility. [Microsoft: Direct Lake](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview)

Our default exercise chooses Import because six rows make inspection and reset simple. If your organizer supplies a supported Direct Lake model over Chapter 7's Delta tables, inspect its actual source binding, identity and refresh/framing behavior and repeat the identical answer/security checks. Record the choice and its constraints. Do not silently switch storage modes during a comparison.

The ratio belongs to the analytical interface. Neither a frontend nor an AI answer should create another definition.

[Chapter overview](../README.md) · [Next section](../03-build-and-trace-the-model/manuscript.md)

