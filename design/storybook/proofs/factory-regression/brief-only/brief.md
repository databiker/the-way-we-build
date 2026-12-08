# Who equips the workshop, and who decides what counts as good work?

**Work order**

> Show how agentic systems engineering builds a shared environment for data, semantic, and application workshops, and how domain stewards define good work in each.

**Central claim**

Agentic systems engineers build a shared environment where people and agents can find instructions, use approved tools, and bring back evidence. The stewards of the data, semantic, and application workshops each define what that evidence must show.

**How it works**

Consider a team building an order report. A systems engineer gives all three workshops a way to publish a work order, attach an example with an expected result, run the relevant checks, and route the result to its owner. A fresh agent can pick up a change and find the applicable procedure. The people who know each craft choose the standards, provide examples, and judge cases the checks leave open.

| Workshop | What the steward decides | Evidence in the illustrative order report |
| --- | --- | --- |
| Data | What one record represents and how to handle a repeated delivery. | The input contains three orders, one cancelled. Ingesting the file twice still leaves exactly those three order IDs, each with its recorded status. |
| Semantic | What the business means by “orders placed.” | For this report, the steward excludes cancelled orders. An agent runs the measure on the three records and returns the expected count of two. |
| Application | What the person using the report must be able to see and do. | A user selects the example period, sees “Orders placed: 2,” and opens the two contributing orders. The app uses the governed measure. |

The cancelled order belongs in the data, falls outside this measure, and should stay out of its drill-down. A working pipeline alone cannot settle those three questions. If review catches a drill-down showing all three records, the application steward can preserve the two-order example as an acceptance check for the next change.

**What a reader should be able to explain**

Given an incorrect count, trace it from records to definition to screen. Name the person who can settle the disputed rule, the evidence they would accept, and the shared capability that lets the next worker find and apply their decision.

**Research grounding**

The work order supplies the three-workshop framing. The book describes the shared environment in Guide 11.01, the fresh-agent exercise in 11.02, and owner review for changes to its conventions in 11.28. Part II distinguishes data contracts, business meaning and application behavior. The order report and its cancellation rule are teaching examples. [Guide 11.01](https://github.com/databiker/the-way-we-build/blob/6698184d02eaa8a322dad2342916594387fb3e9c/book/03-the-workshop/01-organizing-the-workshop/01-the-engineering-workshop/README.md) · [Guide 11.02](https://github.com/databiker/the-way-we-build/blob/6698184d02eaa8a322dad2342916594387fb3e9c/book/03-the-workshop/01-organizing-the-workshop/06-how-do-we-equip-the-workshop/README.md) · [Guide 11.28](https://github.com/databiker/the-way-we-build/blob/6698184d02eaa8a322dad2342916594387fb3e9c/book/03-the-workshop/01-organizing-the-workshop/07-how-do-we-keep-a-shared-workshop-healthy/README.md) · [Part II, topic scopes](https://github.com/databiker/the-way-we-build/blob/6698184d02eaa8a322dad2342916594387fb3e9c/book/02-the-work/README.md)

One concrete mechanism has an external specification. An Agent Skill can package instructions with scripts, reference material and templates, so a steward’s procedure and examples can travel together. The division of responsibility above is the proposed engineering design. [Agent Skills specification, “Directory structure,” checked 2026-12-08](https://agentskills.io/specification#directory-structure)
