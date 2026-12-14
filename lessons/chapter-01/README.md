# What exactly have I opened?

You open GitHub Copilot. There’s a box where you can ask it to do something.

You probably already have a question in mind. Hold on to it for a minute. Look just below the box.

In the window I’m looking at, there’s a name beside **Interactive**. I can click that name and choose another one. That’s the first thing that made me curious.

*If I’m already in Copilot, what am I choosing?*

You’ve opened the GitHub Copilot app. The name is a choice of **model**, the part that generates a response. **Interactive** is a choice of **mode**, how you and Copilot will work together. In this mode you can go back and forth as the work proceeds.

Look a little farther over. **This computer** tells you where work such as opening a file can happen.

You haven’t typed a word, and three decisions are already showing.

![An empty Copilot message box with Model, Interactive and This computer selected. The drawing asks which folder is in use and when a tool needs permission.](01-window/illustrated-lesson/01-copilot.png)

*In this simplified view, you can see what’s selected before you can see what Copilot did.*

### Has it seen my files?

If you’ve ever opened a report and seen exactly the number you expected, you may still have checked the last refresh date. Yesterday’s report could look just as convincing.

I have a similar question here. If Copilot shows the name of my folder, has it read the report inside?

I can’t tell from this screen. I’d look for a successful read in the activity list, where Copilot shows steps it took. I’d check the file’s location and the text that came back. If I can see one line, I can confirm that line. Whether it shaped the answer is a question for later.

For now, I’m curious about the other name on the window. GitHub. I thought that was where people kept their code.

## What is GitHub Copilot?

**GitHub** is a place where people keep project files, follow changes and work together. **GitHub Copilot** is the AI assistant GitHub provides to help people understand software, write it and work on tasks.

You can use Copilot in several places. Someone writing code might have it open beside the file they’re editing. We’re using the desktop app, where you can start with a question.

That distinction matters if you’re looking at a folder on your computer and wondering whether you have to put the whole thing on GitHub first.

You can choose **Open local folder**. You can work with files there without publishing them to GitHub.

![A general question about when orders count goes into chat. A question about our report goes into an agent session with the local June folder selected.](02-copilot/illustrated-lesson/01-start.png)

*When I ask about our report, the files matter.*

### Where would I start?

“When do companies usually count an order?” I’d start with a **chat**. We can have that conversation without choosing a folder.

Now make the question a little more personal. When do **we** count an order in the June report?

I’d start a **session**, a stretch of work on a task. Under **Start session in**, I’d choose the folder for the June report. You might also see a **repository** listed there. That’s a collection of project files and their recorded history. The software that keeps track of that history is called **Git**.

If I’m investigating several reports, I can use **Projects** to keep related sessions together. For one question about one folder, I can start right there.

Tomorrow I can reopen the session from the sidebar or find it under **Manage sessions**. I’ll be able to see what we discussed. If someone revised the report overnight, I’ll check the folder and ask for a fresh read before relying on yesterday’s answer.

That’s quite a jump, from talking about how companies count orders to asking something to go look through my files. Who does the looking?

## What is a coding agent?

A **coding agent** is a system that can work toward a goal by taking steps, seeing what happened and choosing what to try next.

The word *coding* tells you what kind of work it’s equipped for. A folder full of code is a place it can search. It may be able to edit a file or run a check. It can also help you follow a number back to the rule behind it, even if you never ask it to write a line of code.

The programs it can call to do those jobs are called **tools**. One might list the files in a folder. Another might open a file and return the text inside.

You can talk to an agent through a chat box. So if two assistants both offer to fix a mistake, the question I’d ask is, *What can each one actually do here?*

I put a short rule in a file for this chapter. For this check, we started one level up, in the folder that holds both May and June. Try to spot the difference between the name we looked for and the name we found.

![After June/rule.txt fails, a folder listing reveals rules.txt. Reading the corrected path returns the rule to count an order when it ships.](03-agent/illustrated-lesson/01-retry.png)

*A failed read can tell the agent what to check next.*

### What happens when the first try fails?

We looked for `June/rule.txt`. That means a file called `rule.txt` inside the June folder. The read failed. There was no file by that name. The file in the folder was called `rules.txt`. One extra **s**.

An agent could use that failure to decide to list the folder. Once it sees the spelling, it can try again. If two names look equally likely, it can ask you which one you meant.

We tried both paths. The second read returned “Count the order when it ships.”

The files are real. The sequence of decisions is one way an agent could have found the rule.

To change the file, the agent needs a tool that can edit it and permission to use that tool.

Now suppose the response says, “I’d change the wording.” That’s a suggestion. If it says, “I changed the wording,” I’d open the saved file and compare it with the original. A successful read still leaves the edit unconfirmed.

So which part of this system came up with the idea to try again?

## What is a model?

The **language model** is the part that generates a response from what it learned during training and what it receives now.

During training, software adjusts a vast set of numbers inside the model as it learns patterns in language and code. When the model responds, it uses those patterns to predict small pieces of text called **tokens**. A token might be a word or part of one. Each piece it generates becomes part of what it can use to generate the next.

Those pieces can form an explanation. They can also form a request that software knows how to carry out, such as “list the files in June.”

The information the model has to work with on a particular turn is called its **context**. Your message can be part of it. So can instructions and the text a tool returned.

This is why giving the same model one new line can change its answer.

![One model receives the June question alone or with the shipping rule. Only the second input supplies the local definition.](04-model/illustrated-lesson/01-model.png)

*Read these as two ways to ask the same model. Only one includes the rule.*

### Whose name is under the box?

GitHub provides Copilot. Another company can develop the model. For instance, Anthropic develops Claude, which GitHub can make available through Copilot.

Pick a name and you’re asking for that model. If you see **Auto** and choose it, you’re leaving the choice to the service. Auto alone can’t tell you which model answered a particular question. Look for model details attached to that response. If they’re missing, leave the name open.

Now consider our June report. With only the question, the model could explain several ways a company might count an order. Which one do *we* use?

Give it the sentence “Count the order when it ships.” You can paste it in or have a tool retrieve it. Now the model can answer, “Under June’s written rule, we count the order when it ships.” You’ve changed the context without retraining the model. You can check the answer against that line and still ask whether the report follows its written rule.

That leaves a practical question. If I don’t paste the line, how does it get from my computer to the model?

## What is a harness?

The **harness** is the software that manages the work around the model. It prepares what the model receives, makes tools available, handles requests to use them and brings the results back.

I used to picture the harness as a layer between me and the model. That picture helped until I tried to work out who was there *after* the model replied.

The harness is still there. In fact, the model’s first reply can be addressed to the harness.

**Before a reply**, it can put your message together with relevant instructions and a description of the tools. For a reading tool, that description can tell the model what the tool does and that it needs a filename.

**In the reply**, the model can ask to use that tool and supply the name of the file.

**After the reply**, the harness checks the permission rules. It may need to ask you. If the request can go ahead, it calls the tool. The tool tries to open the file. The harness can then include the result in what it sends to the model next.

That can all happen while you’re waiting for a single answer. GitHub provides this coordination in Copilot. You don’t need to install a separate program called “the harness.”

![The harness supplies tool details. The model asks for June/rules.txt. Approval lets the tool read it and the harness can pass the shipping rule back. Declining stops the read.](05-harness/illustrated-lesson/01-harness.png)

*The request to read a file and the result of reading it happen on opposite sides of a permission check.*

### Where did the read stop?

Keep the proposed read of `June/rules.txt` the same. Change what happens to it.

**Approval declined.** The harness stopped the request before the tool ran. That attempt supplies no lines from the file. The model might receive a notice that the request was blocked. Check the approval decision before trying a different filename.

**File missing.** The tool ran and couldn’t find the file there. Check the starting folder. If you’re already inside June, asking for `June/rules.txt` can send the tool looking for a second June folder inside the first one.

**Text returned.** The tool found the line about shipping. It can now be passed back to the model. The result by itself leaves open whether the model used it.

All three could begin with the very same words from you. Where did the rules about what’s allowed come from?

## What has already been configured for me?

Look back at the empty box. I’m less interested in changing every setting now. I want to know which choices I’m about to inherit.

A **default** is a choice the app starts with unless someone changes it. A value can also come from a preference you saved. Your organization might limit which models you’re offered. Seeing a name in a menu rarely tells you who chose it. To find out, check the app’s settings and, for choices your organization manages, its policy.

There can even be instructions you didn’t type. Under **Settings**, look in **Sessions** for app instructions. A repository can have its own instructions too.

“Always quote the rule you found” is guidance the agent can follow or miss. A permission check can actually prevent a tool from running. That difference is worth remembering.

![The selected May folder counts orders when placed. June counts them when shipped. For an order placed May 31 and shipped June 2, select June to use the shipping rule.](06-settings/illustrated-lesson/01-settings.png)

*These cards summarize the two rules. I still need the exact words from the June file.*

### Before you hit Go

Here are the three places I’d look before asking about my report.

**Where will the work run?** Open the location menu. An **environment** is the place tools run, together with the files, programs and access they have there. **This computer** means local work. **Cloud**, when available, uses a separate place hosted by GitHub. Neither label tells you where the model runs.

**Which folder and copy have I selected?** Check the folder under **Start session in**. If you also see **Workspace**, check which copy you’ve chosen. A **worktree** is a working copy of files that Git tracks. Two copies can have the same filenames and different contents.

**When will it ask me?** Open the mode menu. **Interactive** means working back and forth. **Plan** starts with a plan for you to review. **Autopilot** can keep working on its own. Check approvals separately. Under **Tool permissions**, look for **Ask every time** if you want to approve each tool request.

You may see **Effort** and **Context window** too. One concerns how much time the model can spend working through a problem. The other concerns how much information fits at once. I’ll leave both alone for now.

I’ve got two folders on this computer. May and June. Each contains a file called `rules.txt`. May says to count an order when the customer places it. June says to count it when it ships.

An order placed on May 31 and shipped on June 2 could land in a different month depending on which rule I read. And there it is, right beside the empty box. I’m still in **May**.

I switch to **June**.

> When do we count an order in June? Show me the exact rule and where you found it.

That’s my whole request. I hit Go.

*What else went with it?*
