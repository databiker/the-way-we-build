# What is a coding agent?

A **coding agent** is a system that can work toward a goal by taking steps, seeing what happened and choosing what to try next.

The word *coding* tells you what kind of work it’s equipped for. A folder full of code is a place it can search. It may be able to edit a file or run a check. It can also help you follow a number back to the rule behind it, even if you never ask it to write a line of code.

The programs it can call to do those jobs are called **tools**. One might list the files in a folder. Another might open a file and return the text inside.

You can talk to an agent through a chat box. So if two assistants both offer to fix a mistake, the question I’d ask is, *What can each one actually do here?*

I put a short rule in a file for this chapter. For this check, we started one level up, in the folder that holds both May and June. Try to spot the difference between the name we looked for and the name we found.

![After June/rule.txt fails, a folder listing reveals rules.txt. Reading the corrected path returns the rule to count an order when it ships.](01-retry.png)

*A failed read can tell the agent what to check next.*

## What happens when the first try fails?

We looked for `June/rule.txt`. That means a file called `rule.txt` inside the June folder. The read failed. There was no file by that name. The file in the folder was called `rules.txt`. One extra **s**.

An agent could use that failure to decide to list the folder. Once it sees the spelling, it can try again. If two names look equally likely, it can ask you which one you meant.

We tried both paths. The second read returned “Count the order when it ships.”

The files are real. The sequence of decisions is one way an agent could have found the rule.

To change the file, the agent needs a tool that can edit it and permission to use that tool.

Now suppose the response says, “I’d change the wording.” That’s a suggestion. If it says, “I changed the wording,” I’d open the saved file and compare it with the original. A successful read still leaves the edit unconfirmed.

The model can suggest trying again. What takes that suggestion, checks whether it’s allowed and actually calls the tool?
