# Anatomy of Context

“Are we on target?” is four words. Where did the model get **May**, **sales**, and **$8,000 below**?

![Four inputs help the model ask for May sales. A tool returns $92,000 in sales against a $100,000 target. A second request includes those figures so the model can report the shortfall.](anatomy-of-context.png)

## One question, two requests

**Context** is the information the model receives for a particular response. In this fictional example, the first response is a request to use a tool. The second is the answer you see.

| What the app supplies | What it contributes |
| --- | --- |
| Your prompt | “Are we on target?” asks for a comparison. |
| Selected chat history | “We’re reviewing May sales” identifies the month and metric. |
| Instructions | “Show the gap in dollars” explains why the answer gives a dollar amount even though “no” would technically answer the question. |
| Tool description | The model learns that it can request sales and targets by month. The figures are still in the reporting system. |
| Tool call and result | The model asks for May. The app runs the lookup and includes the call and its result in the next request. Now the model can compare $92,000 with $100,000. |

Follow the gold flower from the filing cabinet to the desk. The app can access an entire reporting system, yet two figures and their labels are enough to answer this question.

## The math checks out. Does the answer?

Suppose the lookup quietly defaulted to April and returned the same two numbers. The subtraction would still be correct. The claim about May would be unsupported.

If you build the tool, **return the month alongside the numbers**. If you use the assistant, ask it to show the month, sales and target from the source. Check that the month appears in the result itself. The word “May” in the chat tells you what you asked for, not what the lookup returned.

That small change to the tool is **context engineering**. You improved the evidence available to the model without changing the four words you typed.

## Why leave anything out?

The **context window** limits how many tokens a request can use. Tokens are small units the model processes. On the reasoning models shown schematically in the illustration, input, internal reasoning and the visible answer share that capacity. The gauge shows categories, not fixed proportions.

Even when a full year of reports fits, finding the relevant figures can be harder. In long-document experiments, researchers found that several models performed worse when the needed information appeared in the middle. For a May comparison, start with the May record. If the question changes to “Is this a trend?”, bring in earlier months.

## Sources

- [Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) explains how applications select information as an agent works.
- [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) describes the exchange between the model and the application.
- [OpenAI · Conversation state](https://developers.openai.com/api/docs/guides/conversation-state) explains how the context window accounts for tokens.
- [Liu et al. · Lost in the Middle](https://arxiv.org/abs/2307.03172) tests how the position of evidence affects retrieval and question answering.
