# When an AI agent does the work, what does the engineer do?

Two people ask for the same data under different names. An agent could fulfill both requests and leave the team with two tables to maintain. Who decides how requests like these should be handled in the first place?

![An engineer sets a rule for checking whether requested data already exists. At the green desk an agent applies it to two differently named entries that point to the same table, then returns its location.](what-does-the-engineer-do.png)

The engineer makes a choice before either request arrives. Give the worker access to the catalog. Have it compare what the entries point to. If there’s a match, return the location. If the search establishes that the table is missing, propose creating it. If the worker can’t see enough to tell, have it bring back the open question. A search that stops at a locked drawer can’t settle whether the table exists.

Now look at the worker’s desk. The names on the two cards differ. The matching flowers stand for a shared source the agent can verify. **The agent decides whether today’s request matches an existing table. The engineer decided which evidence should govern that choice and what the agent may do with the answer.**

## Am I the operator?

In this book, *operator* names the person who takes responsibility for how the work gets done. You can do that within your current job, for a single assignment. If you chose what the worker could decide, what it would need to know, and when it should bring a decision back to you, you were doing that engineering. You might also be the person who handles the request tomorrow.

People have always designed ways of working. An AI agent makes one part of that responsibility especially visible: you can delegate a judgment along with a task. Here the worker gets to recognize a match. You still own the decision to trust that match, the conditions under which it counts, and what to change if the rule proves too weak.

Whether the returned table helps the requester answer their question is a further question about the product. You can ask both questions. The first helps you recognize your role even before there’s a product to inspect.

[Next: the three decisions in the operator’s field guide.](../the-operators-field-guide/README.md)

## Sources

The role is this book’s vocabulary. The example adapts the project’s existing work order about checking for a shared data asset before proposing another. [Operator premise](https://github.com/databiker/the-way-we-build/pull/360) · [Follow a work order through the workshop](../the-workshop-and-the-factory/README.md)
