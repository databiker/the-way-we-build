# How can a worker repeat the investigation?

A data engineer stops a proposed migration when the worker is about to build another table. She knows that the sales team calls an item on an order a line. The name is one useful tip. Her more valuable contribution is the question she asks even when she has never seen the table before. What does one row represent, and who already supplies it? A second copy would leave two teams maintaining competing definitions.

Suppose we need the items on an order. An order for a mug and a pen has one order and two lines. A row for the entire order cannot tell us which two items were on it if all we have is its total. The [grain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/) tells us what a row represents. The approved Orders table has one row per order. SalesLines has one per order line. The engineer recommends reviewing SalesLines for reuse. In a real migration the team must still verify keys, meaning, freshness and access.

## What the operator can change

Context is what the worker can draw on for this decision. The previous lesson separates information available to the application, information in a model request and what the answer reflects. An engineer designs how the relevant facts get into the decision. Start from a list of possible matches with reasons, as in W1. A familiar name is a lead.

Turn the intervention into a small investigation the next job can repeat. Before proposing a shared table, look in the approved catalog and the open work tracker by business area. Bring the identifier, owner, status and row definition back together. Compare the required grain to each candidate. Recommend a unique approved match for review, coordinate a matching plan with its owner or ask if evidence is missing or conflicting. The owner settles disputed meaning and a maintainer authorizes changes. The [instruction](worker.md) expresses one lab policy. Use the existing catalog and tracker before building new infrastructure.

That is context engineering in this case. The next job gets a way to discover its own facts. Hard-coding SalesLines would fail on returns. Copying the entire catalog into each request uses space for unrelated information. If names vary, an existing area tag can be enough. When only prose is available, [hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) combines word matches with matches by meaning. A match still needs inspection. The earlier search lesson explores extraction, chunks, embeddings, merging ranked lists, reranking and context limits when a passage goes missing.

## What would justify an intervention?

Follow the fact that changes the action from the versioned source through the lookup result and the outgoing request to the proposal. Match the call and revision before comparing two records. Keep the last place it is present, the first place it is absent and any missing record separate. In the [replay](replay.py), A searches by exact name and finds only Orders. Search the area instead. B returns both records and leaves the grain out of the request. Keep the grain when copying the fields. C returns those same records and sends the grain. Its simple Python policy proposes SalesLines. Compare A with C and B with C to change just one thing at a time.

If a complete request still produces an unsafe edit, hold it and test the behavior. An outgoing request cannot establish what a remote model received or used. If the lookup record is missing, request it or repeat the call with a trace before blaming search or copying. These trials measure a small local policy with invented records. They cannot establish how a live agent will behave.

## Does it travel?

Try a new work order for one row per return line. D finds Returns at one row per return and work item R8 for return lines. Coordinate with Service on R8. A plan is still work in progress. In E, the policy asks for help. Restore the missing row definitions from the same lookup and retry. Ask Service what a row represents if the source itself is silent or disputed. Save a minimal receipt and check the proposed action on both jobs. The next reviewer can rerun it from the same revision. A later lesson covers rebuilding evidence in a fresh session.

Apply the same idea to the book’s ticket exercise. Match Fulfillment rule L1 to a proposed change that affects the label. The broad patch is a constructed failure. Try the paste on both ticket forms and the shipping label after any repair. The rule says to preserve interior spaces on the label. The stored worker solution passes all nine checks. The [local replay](../../curriculum/project/review/replay.py) establishes behavior alone. A real tool trace would be needed to identify a cause.
