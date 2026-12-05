# Build and trace the model

**Status:** Draft manuscript

A correct authoring query is a beginning. Another user's access and the model's actual bindings still need checking.

### 08.06 · Work order 05: Model the business

Save the Desktop model and publish only to the disposable training workspace, using approved capacity/licensing and model publishing rights. Record workspace/model IDs, file commit, refresh version and intended consumers. Import's data is a separate copy; retain the actual endpoint/table version or local file version, according to your route, and refresh evidence.

Configure a static WestOnly role filtering Customer[region] = "WEST" and an AllRows role filtering Customer with TRUE(). The organizer supplies a viewer assigned only to WestOnly, an approved test viewer assigned only to AllRows and a user denied model access. Ensure each viewer belongs only to its intended role: multiple roles can combine access. Test the roles in authoring, then as the real deployed viewers. Elevated workspace contributors can bypass RLS, so the author is not the restricted-reader test. [Microsoft: row-level security](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security)

The West viewer's February total must be 2/1/0.5 and East must not become accessible through another visual or query. The denied user receives no data. The unrestricted viewer matches all answers.csv cases. A user unable to open the report is an access failure, not proof of row filtering. For later app/data-agent paths, recheck that consumer's specific permissions rather than assuming a role test covers every interface.

Record parity as exact eligible/lost counts, the specified numeric tolerance and blank behavior, plus separate access results. Stop on mismatch; allow two identified repairs or 45 minutes, then hand off unresolved model/setup evidence. Tenant execution and RLS checks remain untested in this manuscript run.

### 08.07 · Trace the model to its sources

Choose the West February result and follow it backward: Churn Rate, its two measures, CustomerMonth flags, imported gold.csv, product.py and Chapter 6 deliveries plus corrections.csv. Open actual Power Query source steps and compare their paths with the recorded files; a diagram from memory is insufficient. For connected Import, trace the actual endpoint server/database and dbo.ch07_gold binding, the Chapter 7 notebook reads of dbo.ch06 tables, and their ingestion/delivery evidence. For Direct Lake inspect the real Delta binding.

The deployed service model may depend on uploaded Import data whose refresh source differs from your local path. Record what you can verify and mark unavailable refresh definitions unknown. The Chapter 12 legacy exercise supplies separate upstream definitions to practice this problem; today's new model cannot prove what that older deployment requires.

Keep this model for Chapters 9–10. To reset, use a new practice model name and a new generated output directory; do not overwrite a shared consumer's model. When all practice consumers are removed, delete only the recorded training model/report and generated files with organizer approval. We now have a dictionary with checkable answers. Next a data agent will try to use it.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

