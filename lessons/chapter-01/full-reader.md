# What did I take away?

When I choose a model in Copilot, what am I handing over to it, and how can I tell whether the answer I get is about my files?

## How I’d explain it to a colleague

Watch what happens to “open” in the first picture. A moment ago it was one of several possible words. Now it’s part of the sentence the model has to continue. Training gave the model practice making those predictions. When I ask a question, it draws on what it learned and whatever information it has this time. That’s why giving it a missing line from a file can change the answer immediately.

That makes the menu easier to think about. I can stay in Copilot and switch who made the model, or pick a different member of the same family. I’d start with Auto for everyday work, try a quick model for an edit I can easily check, and try deeper reasoning if I need to reconcile several reports. I’d count the time and credits spent on retries and corrections when deciding which worked best.

Then we’re back at the empty box. The neighboring controls tell me how we’ll work together and where tools can run. None of them tells me what’s been read. I could ask a general question about orders in chat. The word *our* in “our June report” changes the job. Now I want a session in the right local folder. I can do that without publishing it to GitHub.

The missing “s” showed me what an agent adds. It can learn from a failed read, list the folder and try the spelling it found. The harness diagram slows down one of those attempts. The model asks for a read, the harness checks permission, a tool opens the file if allowed, and the harness can bring the result back to the model. If I declined the read, trying another spelling won’t help.

## What I’d do differently

I’d check the environment, working copy, folder and tool permissions before sending the question. I’d switch from May to June and ask for the exact rule and its location. Then I’d look in the activity for the path and the words the tool returned, and compare the answer with them. A successful read of May’s `rules.txt` could give me a perfectly convincing answer for the wrong month. Under June’s shipping rule, the order counts on June 2. That’s a check I can do myself.

## Where I paused

I briefly thought we’d started a new lesson when we got back to “What exactly have I opened?” The first stretch had already answered the model question, and I didn’t yet see why we were going back to the app. The switch from a general question to *our* report pulled it together for me. I also had to picture the folders twice. We choose June for our session, then start one level higher for the missing-letter example. The later warning about accidentally looking inside `June/June` made that switch click.
