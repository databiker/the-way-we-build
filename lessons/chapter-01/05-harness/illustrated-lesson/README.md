# What is a harness?

The **harness** is the software that manages the work around the model. It prepares what the model receives, makes tools available, handles requests to use them and brings the results back.

I used to picture the harness as a layer between me and the model. That picture helped until I tried to work out who was there *after* the model replied.

The harness is still there. In fact, the model’s first reply can be addressed to the harness.

**Before a reply**, it can put your message together with relevant instructions and a description of the tools. For a reading tool, that description can tell the model what the tool does and that it needs a filename.

**In the reply**, the model can ask to use that tool and supply the name of the file.

**After the reply**, the harness checks the permission rules. It may need to ask you. If the request can go ahead, it calls the tool. The tool tries to open the file. The harness can then include the result in what it sends to the model next.

That can all happen while you’re waiting for a single answer. GitHub provides this coordination in Copilot. You don’t need to install a separate program called “the harness.”

![The harness supplies tool details. The model asks for June/rules.txt. Approval lets the tool read it and the harness can pass the shipping rule back. Declining stops the read.](01-harness.png)

*The request to read a file and the result of reading it happen on opposite sides of a permission check.*

## Where did the read stop?

Keep the proposed read of `June/rules.txt` the same. Change what happens to it.

**Approval declined.** The harness stopped the request before the tool ran. That attempt supplies no lines from the file. The model might receive a notice that the request was blocked. Check the approval decision before trying a different filename.

**File missing.** The tool ran and couldn’t find the file there. Check the starting folder. If you’re already inside June, asking for `June/rules.txt` can send the tool looking for a second June folder inside the first one.

**Text returned.** The tool found the line about shipping. It can now be passed back to the model. The result by itself leaves open whether the model used it.

All three could begin with the very same words from you. Where did the rules about what’s allowed come from?
