## Application

You want to check counts.txt in the Stock folder. The GitHub Copilot app shows an empty message box. The model menu says “Auto”. The other selections are “This computer” and “Interactive”. The folder choice is out of view.

What do those settings mean? Can you tell who picked them, where the model runs or when approval is needed? What would you check before sending?

What can you start in this app? Walk a colleague through how a coding agent could use the file to answer your question. Has it read the file yet? What would convince you?

Short notes are fine. Point to the parts of the lesson you used and mention any outside knowledge.

### Reader

- **Auto** lets Copilot choose a model. **This computer** means file tools can run here. **Interactive** means we can work back and forth. I can’t tell who chose those settings, where the model runs, or when approval is needed. I’d bring the folder path into view, confirm it points to **Stock**, and check **Tool permissions**. (*What exactly have I opened?*, *Who picked all this?*, and the illustration)
- I can start a **session** with a coding agent. I’d ask a question about `counts.txt`. The harness puts together what the model receives. The model can request a file read. The harness checks permissions, asks me if necessary, and calls the file tool if allowed. The tool returns text or an error. The harness can pass that back to the model, which can answer or try another step. (*How does a reply turn into work?*)
- I can’t tell whether it’s read the file yet. I’d look for a successful read showing the path to `Stock/counts.txt` and the text returned. That would convince me the tool read those lines. I’d still be unsure whether the model saw or used them. (*Before you hit Go* and the illustration)

I used only the lesson and illustration. I took “Auto” to mean the option the lesson describes for letting Copilot choose.

## Changed condition

One more piece of evidence turns up for the same session.

Read succeeded · Stock/counts.txt · Line 1 of 30 returned · “Count includes returns.”

How does that change your judgment about the file? How much can you say was read, and what can you tell about how the model reached an answer? Point to the part of the lesson you used and mention any outside knowledge.

### Reader

The tool successfully read and returned line 1 of `Stock/counts.txt` — “Count includes returns.” That’s the only line I can confirm. I can’t tell whether it read the other 29 lines, whether the model received that first line, or whether it used it to reach an answer.

I used *Before you hit Go* and *How does a reply turn into work?* No outside knowledge.
