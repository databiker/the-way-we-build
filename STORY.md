# The Way We Build

## The story we are teaching

**Editorial draft.** The learner may never have opened VS Code. Their first question is simple. “What can I ask a coding agent to do, and how will I know it worked?”

In Week 1, they choose a model and give it a local task. They see how project instructions point an agent toward useful files, how it uses tools to find what it needs, and how the result of one action shapes the next. They try the loop in GitHub Copilot. Their first assignment is to add a test to an existing function, change one setting and compare the runs.

When the learner enters Fabric, a business leader wants to understand customer churn. Eight work orders carry the question from source data to a definition of churn the team can defend and a result the leader can use. The final chapters ask how the next engineer can repeat and improve that work.

## The twelve chapters

| Chapter | Learner’s question | What enters the story |
| --- | --- | --- |
| 01 · The agent | How does a model become something I can work with? | Model choice, reasoning effort, context, tools, the agent loop and Copilot. |
| 02 · The Fabric world | Where does the customer data live? | Fabric workspaces, OneLake, lakehouses, tables and what a shortcut points to. |
| 03 · The first work order and identity | Who can create that shortcut, and how do I prove it works? | Scope, acceptance criteria, user and workload identities. In Work Order 01, create the shortcut and query its target as the intended identity. |
| 04 · Git and Azure DevOps | How can a teammate see what I changed? | Git history, branches, working copies and the Azure DevOps work record. |
| 05 · Tools, MCP and skills | How could another engineer repeat the shortcut assignment? | MCP servers expose tools. Skills supply reusable guidance. Repeat Work Order 01. |
| 06 · Data engineering building blocks | How do I bring in the next table? | Notebooks, Spark and SQL, utilities, configuration, parameters and pipelines. |
| 07 · Medallion architecture and products | How do raw records become a churn data product? | Bronze, Silver and Gold, the meaning of one row, and data contracts. |
| 08 · Semantics | How should the team calculate churn consistently? | Semantic models, facts, dimensions, relationships, DAX measures and Direct Lake. |
| 09 · AI-ready data and agents | Can I trust the answer to a churn question? | Business definitions, a Fabric data agent and checks against known answers. |
| 10 · Fabric Apps | How can the business leader explore the result? | A Fabric app lets the leader explore churn. The lesson introduces the frontend, backend and APIs that support that experience. |
| 11 · The engineering workshop | What will the next engineer need on day one? | Discoverable instructions, durable knowledge, templates and the agent’s working environment. |
| 12 · The engineering factory | How do we improve the way the team delivers? | Validation evidence, pull requests, quality gates, automation and orchestration. |

## How Week 1 fits the handbook

The illustrated deck and Chapter 1 each have nine entries. After the fifth, their numbering diverges. Handbook lesson 01.06, *Managing the desk*, covers accumulated conversation context. The deck moves straight to tools and uses slide 9 for *Your First Assignment*. We propose keeping the illustrated ending and treating context management as a handbook expansion. Use the titles to reconcile these drafts, then give each lesson a stable ID across formats. The local test exercise prepares the learner for the first formal work order in Chapter 3.

## A four-field lesson brief

**01.03 · Giving the model time to think**

| Field | Example |
| --- | --- |
| What the learner knows | They have chosen a model for a task. |
| What they learn now | On supported models, reasoning effort changes how much computation the model can spend. |
| Example they can picture | Opening a familiar door is routine. Diagnosing why its mechanism sticks takes investigation. Keep the model and problem fixed, change effort, then compare the answer and elapsed time. |
| What waits | Context comes next. Tools and the agent loop follow. |

**Editorial check**

Could a first-time learner try this example using only ideas the story has already introduced?
