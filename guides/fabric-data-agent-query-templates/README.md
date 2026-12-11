# When should a Fabric data agent write a new query?

![The query press keeps a revenue calculation fixed while a robot swaps region tiles. Three panels explain static examples, templates and generated queries.](guide-293.png)

A region is a value. Revenue is a definition. When the calculation stays fixed, a parameterized example lets the agent reuse a reviewed query. When the question changes from revenue to profit, check whether a different reviewed query covers it. Without a match, Fabric can use the schema and examples to generate a new query.

| Request | What to inspect |
| --- | --- |
| Top five products by revenue in West | A matching static example can run as written. |
| Same ranking in East | The revenue template should bind East and five. |
| Top five by profit in East | A revenue-only template cannot answer this. Inspect the measure in the selected or generated query. |

**Test with a known answer.** Suppose A earns $100 on $90 cost and B earns $80 on $50 cost in East. A leads on revenue. B leads on gross profit. Ask both questions, inspect the run steps and parameter values, then compare the first product with the expected result. A query can execute successfully while ranking by the wrong measure.

The illustrated press represents the reuse decision. Fabric chooses the route at runtime. The panels describe possible outcomes and imply no particular precedence order. Microsoft announced query templates for the Preview runtime on December 9, 2026.

## Sources

- [Microsoft Fabric preview announcement and run-step walkthrough](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/query-templates-in-fabric-data-agents-faster-more-consistent-answers-for-sql-and/5462763)
- [Microsoft Learn on example queries](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-example-queries)
- [Microsoft Learn on evaluating a data agent against expected answers](https://learn.microsoft.com/en-us/fabric/data-science/evaluate-data-agent)
