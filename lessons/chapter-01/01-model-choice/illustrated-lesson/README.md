# What is a model?

I opened GitHub Copilot. I hadn’t typed anything yet. Just below the empty box was the name of a model.

I clicked it. There were more.

What, exactly, was I choosing?

A **language model** is the part of Copilot that generates a reply. It can write a sentence, a page of code or a request for another program to do something. How does one thing learn to do all three?

You’ll often see **LLM**, short for **large language model**. To get a sense of what *large* means, imagine looking inside one. You’d find a vast collection of numbers called **parameters**. During **training**, software adjusts those numbers as the model practices predicting what comes next in examples of language and code.

The result is a model that can use patterns it learned to respond to a sentence nobody has ever written before. Yours, for instance.

![After “You can”, two possible continuations are “change” and “open”. Choosing “open” makes “You can open” the new starting point for predicting “the”.](01-prediction.png)

*Follow “open” into the next line. The words illustrate the process. A word can span several tokens.*

## A whole answer, one piece at a time?

The model works with small pieces called **tokens**. A token can be a word, part of a word or even a punctuation mark.

Given what it has so far, the model estimates how likely each possible next token is. One gets selected. Now the model has a little more to go on. The piece it just produced becomes part of what it uses to predict the next one.

That last bit surprised me. By the time the model is writing the end of a sentence, the beginning of its own sentence is helping shape the rest.

Using a trained model to make predictions is called **inference**. The information it has to work with at that moment is its **context**. Copilot can include your question, earlier messages, instructions and even text it retrieved from a file.

That’s how the same model can give you a different answer after you add one line. You changed what it had to go on. Its training stayed the same.

A model can ask another program to open a file. It can also write “I read the file” and be wrong. If Copilot shows a file read in its activity, open the details if you can. Did the program return the passage the answer depends on? If all you see is a filename, you still don’t know.

If that’s how language models work, why do I need a whole menu of them?

## Why are there so many models?

I can pick GPT, change my mind and pick Claude, and I’m still in GitHub Copilot. So who made what?

GitHub makes the app. Different companies develop the models it offers. Some of the names you might recognize are **families**, groups of related models. OpenAI makes **GPT**, Anthropic makes **Claude** and Google makes **Gemini**.

There’s a second choice hiding in that list. Even if I settle on a family, I may still have several models to choose from.

![GitHub Copilot can offer OpenAI’s GPT, Anthropic’s Claude and Google’s Gemini. Haiku, Sonnet and Opus all belong to Claude.](02-families.png)

*Follow the middle line. One developer, Anthropic, offers several choices in the Claude family.*

## Whose name is under the box?

Take **Claude Sonnet**. Claude tells me the family. Sonnet tells me which branch of that family I’m looking at. I might see Haiku or Opus alongside it. A number can tell me which release I’m looking at. Comparing that number with one on a GPT model won’t tell me which is better. Each company names its own releases.

Why make several versions? The people building models make different choices about how to design and train them. One team might build a model to give you an answer quickly and another to work through a problem with a lot of moving parts. Even within Claude, [GitHub suggests](https://docs.github.com/en/copilot/reference/ai-models/model-comparison) Haiku for quick questions and Sonnet for everyday work. Those suggestions can change with each release.

When I pick a name, I’m asking Copilot to use that model. If I see **Auto**, I can leave the choice to Copilot. To find out which model handled a particular reply, I’d check the details attached to that reply. If they don’t say, I can leave it an open question. The menu alone can’t tell me which files went into the answer, either.

So how much do I need to know about all these models before I can pick one?

## Which model should I choose?

I’d start with a question about the work. **What’s the hard part?**

For everyday work, I’d start with a **general-purpose model** or let Copilot choose. If I’m still figuring out what I want, it helps to have a conversation and see where I get stuck.

If I know exactly what I want and I can check it at a glance, I’d try a **fast, lightweight model**. Think of a small edit or a quick explanation.

If I need to follow a problem through several files, weigh competing explanations or work out how a change could break something else, I’d try a model built for **deeper reasoning**.

![The Operator considers a quick model for small, checkable jobs, a general model for everyday work and deeper reasoning for competing explanations. If a key fact is missing, give it to the model first.](03-choosing.png)

*I can ask a different question about the same files and have a good reason to choose a different model.*

## Why wouldn’t I just pick the most expensive one?

Sometimes I would. If it gets a difficult job right on the first try, it might save me an afternoon.

On many Copilot plans, you can track usage in **AI credits**. Models can have different rates for the tokens they receive and generate. The cost of finishing a job depends on those rates and how many tokens I use across *all* my attempts. And I still have to check the work.

Before switching models, I’d ask what went wrong. Suppose I ask, “Why did we change this?” and the model can only guess. Then I find a note that says, “We changed it so people could use the keyboard.”

I’d give the same model that line and ask again. Now I can check its answer against the note. If it has all the relevant notes and keeps missing how they fit together, I’d try another model on that same evidence.

For work I do often, I pick a few familiar tasks and decide what a good result looks like. I give each model the same requests, information and settings. Which results pass the same checks? How long did it take? How much did I have to correct? How many credits did I use?

Now look back at that empty box. I can change the model and still be in Copilot. What does the rest of the app do?
