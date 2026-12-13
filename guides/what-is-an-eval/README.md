# What is an eval?

An **eval** (short for *evaluation*) is a repeatable test of how well a system does a particular job. The hard part is deciding what evidence would convince you that it worked.

![The same grading rule applies to two example replies. Recalling the waiting shade misses the goal. Explaining how to test a split shipment passes. The owl advises deciding what counts as success before seeing the answer.](what-is-an-eval.png)

## What would count as evidence?

Imagine an AI makes a guide about the human skills involved in working with an agent. One illustration shows an agent announcing that an order shipped while a second box sits on the bench.

A reader says, “One box is still waiting.” **Would you pass the guide?**

| What you wanted to teach | How that reply scores |
| --- | --- |
| Spot the shipping mistake | Pass. The reader caught the second box. |
| Explain a human skill and how to use it | Miss. The reply leaves us guessing what the reader would do. |

Same page, same reply, different verdict. That’s why you choose the test before reading the answer.

## Run the test

1. **Choose a case.** Ask the AI to make a guide that teaches a human skill. Save the request and the finished page.
2. **Set the grading rule.** A passing reply identifies a skill and gives a concrete way to apply it. Accept the reader’s own words. For example, “I’d give the agent one complete order and one split order and compare its answers” demonstrates testing.
3. **Keep the answer out of the question.** Show a fresh reader only the page and ask, “In your own words, what’s happening here, and what would you take away from it?” Asking “How would you test the agent?” would give away the skill.
4. **Grade the evidence.** The reader supplies the reply. The person comparing it with the rule is the **grader**. Save the reply alongside the verdict so someone else can check your reasoning.
5. **Repeat.** If several readers recall only the boxes, try showing the operator designing the test. Keep the question and rule fixed and try both versions with different fresh readers.

One page with several readers tells you about that page. To evaluate the guide-making workflow, repeat the exercise across different topics and newly generated pages. To find out whether readers can actually perform the skill, give them a new order to test.

## Try it

Think of an AI result you recently corrected. Write down what you asked for, one plausible answer you would reject, and the detail that would change your verdict. You now have a first test case and a grading rule.

## Sources and example

- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains tasks, trials, graders and outcomes.
- [OpenAI, Recreate an evaluation in Promptfoo](https://developers.openai.com/api/docs/guides/evals/#recreate-an-evaluation-in-promptfoo) explains how to pair representative inputs with expected outcomes and grading criteria.
- [The Way We Build’s fresh-reader procedure](https://github.com/databiker/the-way-we-build/blob/cf4f2435782dc00ae71cba49a58e4f132f68ff36/README.md#create-a-guide) supplies the open question. The packing scene comes from [What skills do you need to work with AI?](https://github.com/databiker/the-way-we-build/pull/362). The scoring rule and sample replies here are illustrative. They do not report a reader study.
