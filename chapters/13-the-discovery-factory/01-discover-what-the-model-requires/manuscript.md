# Discover what the model requires

**Status:** Draft manuscript

The investigator receives a model address, not a shopping list of tables to build.

### 12.04 · The discovery factory

Start with LegacyChurn's actual workspace/model ID from Chapter 12. Use approved read-only metadata tools and the captured producer definitions. Record tool/version/caller and capture time. Do not modify the model or create work items while investigating.

Trace Churn Rate to Eligible Customers and Lost Customers, to LegacyHistory's flags, to its partition/Power Query source and the original customer-history fixture. Capture the actual deployed binding and refresh provenance: a local Desktop path is not automatically a service refresh path. For this training Import model, its uploaded snapshot may have no scheduled refresh; record that fact instead of inventing a gateway.

Then inspect Region filtering, WestOnly security, consumers and the corresponding LegacyGrowth source binding. Same table aliases do not prove a shared source; compare the canonical location and revision evidence. Preserve aliases as useful display names.

On the local route, open legacy_models.json and campaign.py's discover function. The JSON is a declared constructed snapshot; it is not a metadata extraction tool. Verify each emitted dependency against the declared binding and source list, and inspect the CSV it references. Mark the result constructed even when its shape is valid.

Now deny access to one upstream definition in the exercise. Retain the observed dependency and the access failure as an unknown. “Could not inspect” must not become “no requirements.” The planner can decide what investigation or permission work is needed; discovery must not invent a replacement architecture.

Return an evidence chain another person can follow. The next section standardizes its form without pretending that a schema can establish truth.

[Chapter overview](../README.md) · [Next section](../02-standardize-the-discovery-output/manuscript.md)

