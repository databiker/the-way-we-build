# What is my role when AI can do more of the work?

Imagine an agent has just migrated a report you used to maintain by hand. It shows you the old result and the new one. Both say **120 open orders**. You can delegate the migration. What do you still need to understand for yourself?

![An agent presents two matching open-order counts. The engineer traces the records, learns how dispatch uses the report, and adds the agreed definition and a cancelled-order check to the workshop.](what-does-the-engineer-do.png)

## What does a passing check let me say?

The comparison tells you the totals agree for this run. Open the records and you find that both reports count 18 cancelled orders. That extra observation matters. Matching totals alone couldn’t tell you which records were included, much less what *open* means here.

The agent can trace those records too. Your responsibility is knowing when to ask for that trace and how much weight to give it. Systems engineers have long distinguished checking a stated requirement from establishing that a product serves its intended use. You still need both kinds of judgment when an agent does the implementation. [NASA Systems Engineering Handbook, §2.4](https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/)

## Whose judgment does the next decision need?

Ask the person who opens the report each morning what they do with it. “I use this list to decide what we can ship” gives you a reason to question those 18 records. A finance team tracking unresolved cancellations might have a good reason to keep them. A label in a report can’t settle which use it was meant to serve.

You bring knowledge of how the count is produced. The dispatch lead brings knowledge of the decision the count supports. Together you can decide whether dispatch needs a different definition, a separate view, or an existing report. Quietly subtracting 18 would introduce a business decision under the cover of a technical migration.

## What should change for the next person?

For this report, trace a cancelled order with the dispatch lead and agree on what should happen to it. For the next migration, leave behind the agreed definition, who owns it, and a check using that record. If several reports have different meanings of *open*, keep those differences visible. One surprising result justifies investigation; it takes more evidence to justify a rule for the whole estate.

That is the shift in your role. You can still open the model, read a measure, or fix a join. You also decide when the thing that needs engineering is the way your team builds and checks the next model. The two responsibilities depend on each other. Working through one real record can tell you more about what belongs in the shared workshop than designing a process from a distance.

## How does this compare with industry practice?

OpenAI’s Codex team hit a human QA bottleneck. Engineers made each proposed change runnable on its own and exposed browser inspection to the agent. A problem encountered in individual changes led to a capability other changes could reuse. Their experience illustrates how an engineer can work on the product and on the conditions that make future work reliable. [OpenAI, *Harness engineering*](https://openai.com/index/harness-engineering/)

Anthropic distinguishes tasks with a known sequence from investigations where the model chooses its next step. Here, comparing two totals can be a fixed check; tracing an unexpected inclusion can be an investigation. Lisanne Bainbridge’s research on industrial automation adds a further question: does the person expected to intervene have the knowledge and recent contact with the work to do so? In this example, that means access to the rows, the measure and the person using the result. [Anthropic, *Building effective agents*](https://www.anthropic.com/research/building-effective-agents) · [Bainbridge, *Ironies of Automation*](https://doi.org/10.1016/0005-1098(83)90046-8)

*Operator* is this book’s term for the person taking responsibility for how that work gets done. It can be part of your current job. The report and counts are an illustrative example. As you read, bring one question about your own work: **What must I stay close enough to understand, even when someone else can do it?**

[Next: the three decisions in the operator’s field guide.](../the-operators-field-guide/README.md)
