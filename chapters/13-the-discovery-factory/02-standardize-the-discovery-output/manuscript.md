# Standardize the discovery output

**Status:** Draft manuscript

Two investigators leave records with different aliases. The planner needs to compare their source identities and uncertainty.

### 12.05 · The discovery output contract

Open the local campaign output churn.json, growth.json and failed.json. Each uses version 1, mode, model/workspace identity, capture, evidence, dependencies, measures, security, consumers and unknowns. Dependencies name the canonical source, binding and verified flag. This is our proposed teaching contract, not an official Fabric response schema.

Read campaign.py's validate function. It rejects an unknown version, missing provenance, malformed dependency or an unverified dependency whose unknown reason disappeared. Run the supplied check; then in a disposable record remove the failed dependency's reason/unknown entry and call validate again. It must fail. Restore from a fresh generated directory.

Shape validation is only the first inspection. Follow one evidence reference into legacy_models.json and its binding into legacy_history.csv. Compare Churn Rate's formula and WestOnly statement with the record. For a real deployment, the reference must point to the captured actual definition, not merely this book's example.

Join the two successful dependency sets by training:source/customer-history. You should find one common canonical source despite two consumers. Failed.json retains the same dependency identity with verified false and its reason; it does not contribute a fictitious verified source or erase a requirement.

Record verified here means verified against the stated evidence level. A constructed capture never becomes deployed evidence because its field says true. Keep mode, capture and provenance beside every result. Version changes need explicit consumer handling; a parser that ignores an unknown version can quietly misread meaning.

The planner can now compare like records. Next, we will keep those semantics intact when several investigations run together.

[Chapter overview](../README.md) · [Next section](../03-run-discovery-at-scale/manuscript.md)

