# What is my role when AI can do more of the work?

Suppose the agent does everything you used to point to as evidence of your expertise. It builds the model, writes the tests, traces the dependencies and explains its design clearly. You read the explanation. It makes sense. **Do you understand the system now? What could you do to find out?**

![An engineer opens a passing test and finds the same assumption as in the agent’s design. Dispatch and finance follow one cancelled order to different obligations, then compare two ways of representing it.](what-does-the-engineer-do.png)

## The test that passes under either design

An agent proposes one shared rule: a cancelled order is closed. Its test creates a cancelled order and checks for a closed status. Everything passes. Ask the same agent to implement a different rule tomorrow and it could produce an equally coherent change, test and explanation.

Look at one order while a refund is still pending. Dispatch has finished its work. Finance owes the customer money. Both teams understand the record. They use it to make different commitments. The test gives you evidence that the implementation follows the selected rule. To choose a rule, you need evidence that could count *against* it. Ask whose work would disappear from a queue if the order were marked closed today. That question can uncover a failure the original suite was never designed to detect.

This is a fictional case. The distinction between satisfying a requirement and serving an intended use has a long engineering history. [NASA Systems Engineering Handbook, §2.4](https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/)

## The expertise you used to acquire while building

Peter Naur argued in 1985 that a vital product of programming is the understanding a team builds of how a system represents the world. You see that understanding when someone can explain a design choice, connect it to an unfamiliar situation and work out how to change the system. A listing of the code gives the next engineer material to learn from. Acquiring that understanding takes work. [Naur, *Programming as Theory Building*](https://www.sciencedirect.com/science/article/pii/0165607485900328)

Building the old report by hand would have given you opportunities to notice odd rows, argue about the word *open*, and remember the incident that led to a special case. Delegating the build also delegates some of those encounters. You gain time. You now have to choose where direct contact with the work is worth spending it.

Try this before accepting the generated explanation: predict what happens to **both queues when the refund settles tomorrow**. Then let the agent trace that order through the actual system. Where your prediction differs, inspect the dependency together. You’re finding out whether you have an account of the system you can use under changed conditions. Being able to repeat its explanation is a much weaker test.

## A design commits people to a meaning

One design closes fulfilment at cancellation and tracks the refund separately. Dispatch can act immediately, but finance needs a reliable link to the outstanding refund. Another keeps the overall case open until the refund settles. Finance retains a single outstanding case, but dispatch needs an independent fulfilment signal. Either can work. A shared model that publishes one ambiguous *closed* flag pushes the unresolved decision onto every team that consumes it.

You can ask the agent to find affected reports, implement both alternatives and show which records move. The people responsible for shipments and refunds can tell you which obligation would be missed. Your engineering decision is what can safely be shared, where the meanings must stay distinct, and which evidence would justify changing that boundary. That may lead to two views of the same event and one shared record of what actually happened.

Research on automation separates gathering information, interpreting it, selecting an action and carrying it out. Those activities can be delegated to different degrees. You can give an agent wide latitude to investigate downstream effects while requiring the people who own an obligation to agree before changing its meaning. [Parasuraman, Sheridan & Wickens, *A Model for Types and Levels of Human Interaction with Automation*](https://pubmed.ncbi.nlm.nih.gov/11760769/)

## What belongs to you now?

In OpenAI’s harness-engineering experiment, human QA became a bottleneck. Engineers gave each proposed change a runnable copy of the application and equipped Codex to inspect it. That was a change to what future workers could observe. Our order example exposes another possibility: the worker can already observe both queues and the unresolved question is who has the authority to redefine them. Giving it another tool solves only the first kind of problem. [OpenAI, *Harness engineering*](https://openai.com/index/harness-engineering/)

Your role reaches across those levels. Sometimes the work is opening one order and following it yourself. Sometimes it is getting two people with legitimate, competing needs to examine the consequences together. Sometimes it is changing the workshop so every future migration checks the boundary they agreed on. The hard part is diagnosing which situation you’re in. If you become too distant from the records, the users or the implementation to challenge a convincing account, formal approval gives you little practical control. Bainbridge described that risk decades ago for people expected to take over automated systems under abnormal conditions. [Bainbridge, *Ironies of Automation*](https://doi.org/10.1016/0005-1098(83)90046-8)

This book calls that engineering responsibility *operating*. You can share it with colleagues and exercise it as an individual contributor. Bring one question to the workshop: **If the assumptions changed tomorrow, could I explain what would break, who would feel it, and how we could find out?**

[Next: the three decisions in the operator’s field guide.](../the-operators-field-guide/README.md)
