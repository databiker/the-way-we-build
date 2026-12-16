# Chapter 5 · Change one thing

*I turned up the effort and got the right answer. Was it the effort?*

Here’s the request we made in [The workshop](../04-the-workshop/README.md).

> Open the README at the top of this project and quote its first line exactly. If you can’t verify it, say so.

Suppose the first reply gives us a chapter title. We switch to High, ask again and get `# The Way We Build`.

We may have just learned something useful about High. We’ve certainly learned something about the hazards of the word *again*.

The second attempt can inherit the first. Perhaps the agent has already opened one README and ruled it out. Perhaps our correction gave it a better place to look. Even with identical inputs, the model might produce a different answer.

We have two answers and several explanations. How do we tell them apart?

Let’s start with a question we can settle without guessing what happened inside the model. **On each attempt, did the first line of the book ever reach it?**

## What did we actually send?

There are two perfectly legible first lines in our experiment. The project README begins with `# The Way We Build`. The one in the Chapter 3 folder begins with `# Chapter 3 · A machine that can act`.

We wrote a small program that reads both. We choose which passages to offer, in which order, and how many will fit. Each passage carries the name of its file. We stop just before we would hand the assembled evidence to a model. There’s no further opportunity to open a file in this exercise.

For the first attempt we supply only the Chapter 3 passage. Now let’s improve the prompt.

> Include the leading # and the space after it.

That’s useful. A reader who might have dropped the punctuation now knows to keep it. Run the program again and look at the evidence. It still contains exactly one chapter heading.

An answer could spell the title correctly from memory. We asked for a quotation from this copy. **What would let us tell a faithful quotation from a lucky guess?**

## Would a bigger window help?

Imagine a reading stand with room for one slip of paper. A clerk takes the first slip from a pile, puts it on the stand and sets the rest aside. That’s the entire selection rule in our program.

We restored the original request. We tried a larger stand. Then we tried changing the pile.

![With only the chapter slip offered, two spaces leave one empty. With chapter then book offered, one space cuts the book off and two admit both. Offering the book alone fits it into one space.](reading-stand.png)

*Compare the middle two rows. Now compare the second row with the last. Two different changes brought the book into view.*

A model’s **context window** has a limit measured in tokens. Our stand counts whole passages so we can see exactly what falls off. Real applications may shorten a passage, summarize earlier turns or reserve space for the reply.

If retrieval never found the book, the extra space sits empty. If the book arrived second and the limit excluded it, more room helps. Removing the chapter slip also works here. Try that on a request to *compare* the two headings and we’ve just thrown away half the evidence.

There’s a third possibility. The passage arrived intact and the reply still got it wrong. Our program can’t tell us how well a model will use what fits.

## What does High change?

Open the model picker in the GitHub Copilot app. Look at the name beside the effort setting. There are two quite different experiments hiding in that menu.

With **a named model** selected, we can change which model handles the request. Some models also offer a reasoning effort control. Holding the model fixed and raising **effort** lets it spend more time working through the problem. The reply may take longer. Where the app offers a window size, that’s a separate choice about capacity.

With **Copilot Fusion** selected, we’ve asked Copilot to choose how to handle the work. It might use one model. It might have another review a draft. Fusion’s Standard, High and Max settings influence those choices. A switch from a named model to Fusion High changes who chooses the model and can change how many steps there are.

The word *High* alone won’t tell us which experiment we ran. Look at the session’s record of the steps and models it shows. Leave any gaps in that record open.

A successful read tells us the tool got the passage. The application may still shorten or omit the result before the next model call. Our replay lets us inspect that handoff. In a product that hides the assembled input, we may have to leave the opening question unanswered.

If an agent can search, a different model might think to open the missing file. That would be a useful improvement. We’d want to see the read that made it possible.

## What would make us switch?

Keep the original request. Before looking at answers, decide what earns a pass. For this task we want a successful read of the top-level file in the chosen revision and an exact quotation. Record an honest “I can’t verify it” separately. It’s a safe response, though we still need the title.

Start fresh each time. Use the same project revision, instructions, tools, permissions and starting folder. Record the client version and the settings it actually offers. Then make one comparison at a time.

- **Model.** Try two named models at a shared effort and window size where possible. If a tool changes too, label the result as a comparison of the two setups.
- **Effort.** Keep one model and compare two supported levels. Look for a change in verified answers, time and usage.
- **Fusion.** Compare the setup we’d otherwise use with a chosen Fusion level. We’re testing the service’s choices as a whole.

Repeat each pair on work we expect to do again. Alternate which goes first. Count failed attempts and retries in the time and credits spent getting usable results.

If both settings reliably quote the title, we have little reason to pay more for that job. If one consistently finds the right source across unfamiliar projects, we might happily wait for it. One success apiece tells us very little about either pattern.

## Where will it wait for me?

Open the other menu. Suppose we want to see a plan before the agent edits the book.

In an **Interactive** session we can work back and forth. **Plan** gives us a chance to inspect the proposed approach before implementation. **Autopilot** lets the agent continue making decisions that might otherwise bring it back to us.

Does the agent have permission to write? That’s a different question.

![Three separate decisions precede a saved file. The session proceeds to implementation, the tool policy allows a write, and the account can write at the destination.](write-gates.png)

*Following the plan gets us as far as a proposed action. The file can still be missing.*

Take GitHub’s command-line client. With manual approval in Autopilot, a tool request that needs our approval can be denied automatically. The agent can keep going without us and still be unable to finish. Conversely, an interactive session may already have permission to edit.

We tried the last part ourselves. Our program proposed saving the same title twice in a temporary folder. With the write blocked, there was no file. With the write allowed, we opened the file and read back the title. That was our own little permission check. We didn’t run Copilot.

If the book must stay untouched, give the session read-only access to it and check for other routes that could change it. To review a plan, ask to see the plan. We may want both.

## Why do I keep explaining this?

Every time we start a session, we find ourselves typing “the one at the top of the project.” Where could that knowledge live?

![The request specifies exact punctuation. The project supplies the root file and its passage. The publishing check compares the source and quotation before accepting it.](three-decisions.png)

*The same sentence can ask for all three. The surrounding system gives us three different places to do the work.*

When we care about punctuation for this particular answer, we can say so. Choosing how to express the task is **prompt engineering**.

When every session needs the same source, we can arrange for the application to resolve the project root and supply the passage with its path and revision. Choosing what reaches the model and when is **context engineering**.

When we promise readers that every published quotation matches its source, we can make the publishing program compare the cited passage with the trusted copy and hold back a mismatch. Designing how the software directs and checks the work is **harness engineering**.

These overlap. A saved instruction becomes context when the application includes it. It still takes a program with access to the trusted copy to perform our comparison reliably.

For a job that only ever needs the first line, that program could simply return it. We can save the model for a more interesting question.

## Would you keep the same check?

> Do these two READMEs disagree about what the book is for?

Suddenly we need the passage we threw away. We’ll need more than the first line of each file, too.

Our old check could establish that both quotations are genuine. It could pass two perfectly accurate quotations about entirely different subjects. What would convince us that the author of the answer had found a disagreement?

We’d ask for the two claims side by side, who or what each applies to, and why they can’t both be true. A chapter can have a narrower purpose than the book it belongs to. Perhaps the most valuable answer is the one that notices the difference in scope.

Now we have a reason to try a higher effort setting. Give both attempts the same passages. Look for the distinction about scope. Check the quotations either way.

We began with a row of controls under an empty box. We can now ask a much better question before touching one.

**What would we have to see to trust the next answer, and which part of the system could give us that evidence?**

### Sources and further reading

- [Repeat the experiment](record.md) with the [program](replay.py) and [recorded results](results.txt). The source selection and temporary writes ran locally. The opening exchange and the settings comparisons are exercises. We measured no model performance.
- GitHub’s [model picker](https://docs.github.com/en/copilot/how-tos/github-copilot-app/choose-a-model) and [app sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) describe the controls available for supported models. [Copilot Fusion](https://docs.github.com/en/copilot/concepts/models/copilot-fusion) explains the choices the service can make. Available models depend on access and policy.
- Compare [how Copilot manages context](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) with our simple passage limit. [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) tested how models used information at different positions. Its results concern the models and tasks studied.
- GitHub explains [Autopilot in the app and CLI](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/autopilot) and [what happens to CLI approval requests](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode). Product descriptions checked December 16, 2026.
