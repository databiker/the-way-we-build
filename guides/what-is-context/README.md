# What is context?

**Context is the information a model receives for its current response.** Your question is part of it. So are any instructions, earlier messages, images and tool results included in that request.

![A robot at a green desk gets a copy of a cabin rule from a filing cabinet. Before the lookup it asks which rules apply. Afterward it can say the dog is welcome on a leash.](what-is-context.png)

## Can we bring the dog?

You've booked a cabin. The rental agreement is in your files, and your AI assistant has permission to search them. You ask, “Can we bring the dog?”

Look at the first little desk. The model has your question. It could guess what cabin owners usually allow, but it has no evidence about **this cabin**.

Now follow the gold flower. The assistant searches the agreement and includes one passage in the next request.

> Dogs are welcome on a leash.

The original stays in the cabinet. The copy on the second desk gives the model enough information to answer and explain the condition.

## What fits on the desk?

The **context window** is the desk’s size. **Context** is what’s on it right now. The desk can look different on every request, even within one conversation.

Suppose you switch cabins and ask, “What about this one?” The old rule might still be on the desk. A confident yes could be perfectly accurate for the cabin you just canceled.

Try asking, “Find the pet policy for our new cabin. Show me the cabin name and quote the line that answers my question.” Then check both against the booking. The right passage gives the model evidence, and seeing it lets you check the answer.
