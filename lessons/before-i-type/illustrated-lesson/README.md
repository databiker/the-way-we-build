# What exactly have I opened?

You open GitHub Copilot. There’s a box where you can ask it to do something.

Before you type, look just below the box. In the window I’m looking at, there’s a name next to **Interactive**. Click the name and you may find other names to choose from.

If I’m already in Copilot, what am I choosing?

**GitHub Copilot is the app you opened. You’re choosing a model for it to use.** A model is software trained to generate a response from the information it receives. GitHub provides the app. Another company can supply the model. You might even see an option to let Copilot choose one for you.

Copilot can start with choices already in place for which model to use, where to work and how to work with you.

## How does a reply turn into work?

One response a model can give is a request to read a file. Something still has to open it.

That’s where the **harness** comes in. It’s the software around the model that manages the work. It puts together the information the model receives. When the model asks to read a file, the harness checks whether it can go ahead. It may need your approval.

If the read is allowed, the harness calls a **tool**, a small program that reads the file. The tool can return text or an error. The harness can send that result back to the model. Now the model has something new to respond to.

Put those parts together and you have a **coding agent**. It can work through a task in several steps, using what came back from one step to decide what to try next. One stretch of work together is called a **session**.

A chat with another assistant might look just like this one. To find out what it can do, look at the tools it has and when it can use them.

## Who picked all this?

Look at the box again. Here are two more choices I found before I typed a word.

**This computer** tells me where work like opening files can happen. I still have to look separately to see which folder I’m working in. Where the model itself runs is a different question.

**Interactive** is a mode. It means we’ll work back and forth. Will Copilot ask me every time it uses a tool? There’s a separate setting for that, called **Tool permissions**.

You may also see **Effort**, which lets you adjust how much time the model can spend working through a problem. We’ll come back to that one.

Some choices come with the app. Others can be saved from your settings. If you use Copilot at work, your organization can limit what’s available. The label tells you what’s selected. It rarely tells you who picked it.

![An empty GitHub Copilot box. This computer tells us where file tools can run. The folder is a separate choice. Model selects what generates a reply. Interactive means working back and forth. Check Tool permissions for approvals.](01-copilot.png)

*A simplified view of the choices around the box. Model stands in for the name you might see beside Interactive.*

## Before you hit Go

You’ve saved this month’s report on your computer, in a folder called **June**. Copilot says **This computer**. The folder it shows is **May**.

Which one would you change?

I’d leave **This computer** alone and switch the folder to **June**.

And if I wanted to know whether Copilot actually read my report, I’d look for a successful read showing the file’s location and the text that came back. A filename alone leaves me guessing. A few lines show me what the tool returned. I still don’t know whether the model saw those lines or used them in its answer.

The box is still empty.

*When I hit Go, where does my request go?*
