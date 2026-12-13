# How does an AI system decide what the model gets to see on each call, and what happens to everything else?

[Original research question](../../research/context-engineering/README.md)

The reader has used an assistant for ongoing project work. They want to understand why an assistant can find a document and still miss a change. By the end they should be able to identify the last point where an exception was visible and say what evidence would narrow down the cause.

Investigate how a system selects evidence, how coverage and freshness affect a conclusion, what persists across calls, and how to test whether a model used what it received.
