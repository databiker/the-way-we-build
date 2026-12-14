# Context engineering across two messages

A generative transformer produces tokens one at a time. Attention weights relationships among earlier tokens.

Context is the information the model has to work with for the current response. The context window is the limit on how much fits in one call. Context engineering means choosing what the model needs, when to bring it in and what to carry forward. This includes decisions made by the person giving instructions and by the software around the model.

A token is a unit the model processes, such as a word or part of one. Instructions, selected history, the new message, tool descriptions, file excerpts and the generated response all use capacity. Some models count internal reasoning as well. If an illustrative window holds 8,000 tokens and the input uses 6,000, at most 2,000 remain for generation. Other limits can reduce the visible reply.

A follow-up relies on what the application includes or retains for the next call. It can carry earlier messages and the previous answer forward, use a summary or omit some history. The text on screen can therefore differ from the model’s current input. A summary saves space and can lose the exact words of an instruction. A tool description lets the model ask to read a file. The returned passage can enter a later call and take space there.

Inspect the input for a review. An instruction can say how to review. The draft supplies the material. The original request supplies the standard. Withhold just the standard, restore it and then change it. Keep the draft and instruction fixed so the effect of context is visible. Identify what the model can recover and what it would have to guess. When an exact condition matters, keep it alongside the relevant source text or make the original available for retrieval. Give a clear goal, identify the material, preserve constraints and say how to check the result. When the needed source is unavailable, ask for it. Test the reply against the original. A fact that fits can still be overlooked.

The previous lesson covers training and what the model receives. Details of retrieval algorithms and long-term memory can wait for separate questions.

## Designing a context window for a task

Start with the next decision. Identify the smallest set of authoritative inputs needed to make it. Put reusable behavior in standing instructions, the current goal and boundaries in the task, and relevant evidence in the request or behind a tool the agent can use. Keep changing facts in a current source. Summarize earlier attempts and keep the exact wording of any constraints the next step depends on. Exclude distracting examples and rejected alternatives unless they change the decision. Make room for tool results and an answer. Choose what to keep, fetch, shorten and leave out deliberately.

Inspect the actual input when available. Compare an answer with the source, then remove or change one piece of context in a fresh run. Decide in advance what should change. If the original request is missing from a review, ask for it. If the request changes, the same draft could deserve a different verdict. A small comparison can reveal a missing dependency. Repeat before drawing conclusions about reliability.

For repeatable work the harness assembles each order’s input, executes tools and checks actual outcomes. Separate stable rules, work-order data and per-run state. Test repeated executions of one order and different orders against their acceptance criteria. Track first-pass success on valid work separately from correct stops when required information is missing.

For coding agents distinguish chronological discovery, position within a request and instruction precedence. The harness can gather files before a call or return selected results after a tool runs. Extra input consumes tokens and may add conflicting signals. Inspect the event trace and request separately. Scope persistent instructions, retrieve relevant files and preserve room for the reply.
