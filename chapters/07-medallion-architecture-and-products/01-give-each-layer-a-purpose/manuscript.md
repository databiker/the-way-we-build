# Give each layer a purpose

**Status:** Draft manuscript

The receiving table contains two copies of e5 and a customer with no identifier. The delivery is correct according to its receiving contract. Is it ready to answer churn?

### 07.01 · Medallion architecture

Picture three work areas: receiving, shared preparation and finished products. **Bronze**, **Silver** and **Gold** name responsibilities in a medallion design. Bronze retains source-oriented evidence; Silver makes reusable, conformed records; Gold serves a defined consumer. Naming three folders does not perform any of those checks. [Microsoft: medallion architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture)

Before cleaning anything, decide what a finished row means. Our product has one row for each of three known customers in each supplied month, January and February 2026. Months are calendar months labeled YYYY-MM; these are source period labels, not timestamps needing timezone conversion. A missing observation means unknown, never automatically inactive. January has no preceding observation in our fixture, so it supplies a baseline, not evidence of churn.

The source owner supplies two additional [correction records](../02-conform-and-publish-shared-data/practice/corrections.csv): revision 2 of e4 changes C101's February seats from 12 to 11; e7 supplies C103's previously missing February inactive observation. A larger revision supersedes the earlier version of the same event. Two different events claiming one customer-month are an unresolved conflict and stop publication. Those are explicit teaching rules, not a universal source-system convention.

Predict the final February states: C101 active, C102 inactive, C103 inactive. Before the correction arrives, C103 is unknown. We keep that distinction visible rather than rewrite history to make a neat ratio.

### 07.02 · Bronze: preserve the source

Open Chapter 6's January and February CSVs and the new correction file. They contain nine delivered records together: three plus four plus two. Keep original region spelling, both copies of e5, the blank key and correction revision. Capture source file, event ID, revision and delivery context before changing their meaning.

A shortcut can provide source-aligned access, but it is not a historical archive. If the target changes, a reference alone cannot reproduce an earlier state. For this fixed local exercise, the committed CSVs are the reproducible source evidence; actual retention requires an explicit design.

Assign these operations to work areas: preserve e5's duplicate delivery; collapse identical replay; normalize region; determine February's transition. The first belongs to receiving evidence, the next two to reusable conformance, the last to the product. Ask why a second model should not have to repeat customer standardization.

We will use a tiny local reference implementation next. It demonstrates these rules without claiming a distributed Fabric run. The same design can be deployed only after its storage and identity checks are completed.

[Chapter overview](../README.md) · [Next section](../02-conform-and-publish-shared-data/manuscript.md)

