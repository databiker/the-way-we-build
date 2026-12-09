# Three ways to revise a page in The Worker

[Inference](#inference) · [What the reruns showed](#what-the-reruns-showed) · [Tool results](#tool-results) · [Prompt examples](#prompt-examples) · [Reader check](#reader-check)

**Review only.** Each proposal uses the existing picture and addresses the same question. Expand **Before** to compare the original reading text with **After**. Inference also keeps the earlier rewrite for comparison. The links to the complete pages point to [the baseline](https://github.com/databiker/the-way-we-build/tree/dd8567ed220ac048cc761abcc38661ec256bc62d). The excerpts omit status, navigation and production links. Local links point back to the same files.

[Work order 270](https://github.com/databiker/the-way-we-build/issues/270) follows the [Worker critique](the-worker-editorial-critique.md). The [token and context experiment](https://github.com/databiker/the-way-we-build/pull/260) tests combining pages. Here we leave the page boundaries alone and try the [editorial references](../editorial-references.md) on three different teaching problems.

## Inference

**01.13 · What happens when a model answers?** · [Complete original](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/README.md) · [Research](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/research.md)

<details>
<summary><strong>Before</strong> · Read the original with its picture</summary>

![Three stages of text inference. A supplied passage, “The cat sat on the mat,” and question, “What did the cat sit on?”, enter a trained model. It estimates possible next tokens; A is selected. The reply grows from A to A mat to A mat. A return arrow includes the generated token in the next step. Weights stay unchanged; token boundaries are illustrative.](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/01.13-what-happens-when-a-model-answers.png)

When you ask a trained language model a question, it uses what it learned during training to generate a response. This is called **inference**.

Imagine supplying the sentence “The cat sat on the mat” along with the question “What did the cat sit on?” The application prepares the input for the model, including any supplied instructions and information. The model reads it as tokens (small pieces of text) and calculates a probability distribution over possible next tokens. A generation procedure selects one, appends it to the input sequence, and repeats using the original input and what has been generated so far. The answer builds up, piece by piece: “A” → “A mat” → “A mat.” Generation ends when a stopping condition is met, such as an end-of-sequence token or a length limit. The picture shows a simplified example, not a recorded model run; actual token boundaries depend on the model.

[How autoregressive text generation works](https://huggingface.co/docs/transformers/en/llm_tutorial) · [A worked chat-model inference example](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html)

Now change the supplied sentence to “The cat sat on the chair.” The same trained model can produce a different answer because its input changed, not because it was retrained. Ordinary inference uses the trained numerical weights without updating them. It does not automatically retrieve the correct answer from a database or verify that what it generates is true. An application can supply additional information or tools; those are separate capabilities.

[Using a trained model without gradient updates](https://openai.com/index/language-models-are-few-shot-learners/)

**Training changes the weights. Inference uses them to generate a response conditioned on the input.**

</details>

<details>
<summary><strong>Earlier rewrite</strong> · The version that prompted the rerun</summary>

![Three stages of text inference. A supplied passage, “The cat sat on the mat,” and question, “What did the cat sit on?”, enter a trained model. It estimates possible next tokens; A is selected. The reply grows from A to A mat to A mat. A return arrow includes the generated token in the next step. Weights stay unchanged; token boundaries are illustrative.](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/01.13-what-happens-when-a-model-answers.png)

The model has written just one letter, **A**. What can it use to decide what comes next?

Follow the blue arrow back to the middle. The model still has the sentence “The cat sat on the mat” and your question “What did the cat sit on?” Now it also has the start of its own answer. **Each piece it writes becomes part of what it reads next.**

Using a trained model this way is called **inference**. The application prepares the input, including any instructions. The model reads small pieces of text called **tokens** and estimates how likely each possible next token is. The software generating the reply selects one and adds it to the sequence. Then the model makes a fresh prediction using that longer sequence. [How text generation works](https://huggingface.co/docs/transformers/en/llm_tutorial)

Look closely at the last two lines. The only thing added to `A mat` is a period. That tiny change takes another trip around the loop in this illustration. A period can end a sentence while the reply keeps going. The software can stop when it selects a special end token or reaches a length limit. This is an illustration of a possible reply. The exact token boundaries depend on the model. [Worked example of model input and predictions](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html)

Now replace *mat* with *chair* in the sentence you supply. The same model could answer “A chair.” Its input changed. Its **weights**, the numbers adjusted during training, stayed put. [Using a trained model without updating its weights](https://openai.com/index/language-models-are-few-shot-learners/)

That also explains a limit. The model can continue a mistaken account just as fluently. Generating the next token doesn’t automatically look up a record or verify a fact. An application can supply a source or arrange a separate check.

**During training, the weights change. Here, the reply grows while the weights stay the same.**

**Earlier editorial assessment**

**What changed.** The original explains the whole loop in a single paragraph. The revision stops at `A`. Following it back along the arrow, as one might follow [a single ring](../editorial-references.md#the-arrow-skips-the-interesting-part), lets the reader identify the new input to the next prediction. The period earns a second look.

**Where it fits.** [Training](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/02-how-does-a-model-learn/README.md) already used the cat to explain how weights change. Keeping the cat makes the new question easier to see. What changes during an answer? [Tokens](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md) can then explain why counting words would miss some of those steps.

**Editorial call.** Try the new middle. Keep the original's quicker definition for someone arriving here directly. The extra attention to the period is useful only if readers see it as one possible split.

</details>

### After the rerun

![Three stages of text inference. A supplied passage, “The cat sat on the mat,” and question, “What did the cat sit on?”, enter a trained model. It estimates possible next tokens; A is selected. The reply grows from A to A mat to A mat. A return arrow includes the generated token in the next step. Weights stay unchanged; token boundaries are illustrative.](../../book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/01.13-what-happens-when-a-model-answers.png)

When the reply is just **A**, how much of your message has the model seen?

In the picture, all of it. The app prepares the sentence about the cat, your question and any instructions as small pieces of text called **tokens**. [What goes into a chat model](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html)

During **inference**, a trained model generates a reply. Its **weights**, the numbers adjusted during training, stay fixed. [How a model uses new information without retraining](https://openai.com/index/language-models-are-few-shot-learners/)

In the middle panel, the model estimates how likely each token is to come next. The generation procedure selects **A**.

Follow the return arrow. The next prediction uses the sentence, the question and now **A**. The reply grows to **A mat** and then **A mat.** Generation can stop at a special end token or a length limit. These steps are illustrative. Token boundaries vary by model. [How text generation works](https://huggingface.co/docs/transformers/en/llm_tutorial)

Suppose you send the model this notice and ask, “Are we still meeting on Friday?”

> See you on Friday.
>
> We’ve moved the meeting to Monday.

The reply could start with **No**. Leave out the last line and **Yes** would fit.

Now keep both lines and the same question. Which day fits next?

- “No, it was moved **from** …”
- “No, it was moved **to** …”

Friday fits after **from**. Monday fits after **to**. Like **A** in the picture, the word just written becomes input for the next prediction.

Checking the notice against your calendar would take a separate step.

**The last line you supply can shape the first word of the reply. The words already in the reply help shape what comes next.**

### What to weigh

**Keep the two questions.** One changes the notice. The other changes just one word in the reply. A reader can predict two different days without changing a single fact. The return arrow explains why.

**What still takes a leap.** Both completions are accurate. The page leaves the reader to work out how an early mistake could shape the rest of an answer. If that is the lesson we want, try this alternative in place of the two completions. This is an editor’s alternative. Neither writer saw it.

> Keep the Monday correction. Suppose the answer begins “Yes” and continues “I’ll see you Friday.” Is that second phrase another reason to believe the meeting is on Friday?
>
> The model already had its own “Yes” to continue from. The rest of the sentence can fit that opening even when the opening conflicts with the notice. Check the date in the notice before you put it on your calendar.

I would keep **from** and **to** here. The example builds on [training](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/02-how-does-a-model-learn/README.md) and leaves [token boundaries](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md), [selection](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/05-why-can-the-same-question-get-different-answers/README.md) and [factual reliability](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/01-models-and-reasoning/06-why-can-a-model-sound-right-and-still-be-wrong/README.md) to their own guides.

### What the reruns showed

Two fresh AI writers worked separately from the [one-sentence assignment](https://github.com/databiker/the-way-we-build/issues/53), the canonical guide, its research, illustration and neighboring pages. Each received the guidance for its run. Neither saw this comparison, the editorial discussion, the example used to test readers or a suggested lesson. The work was limited to prose.

| What the writer saw | What the writer found |
| --- | --- |
| [Follow a detail to a consequence](https://github.com/databiker/the-way-we-build/commit/3fc91e3b8bafcaa2529ac1230d3b5325f7dd584a) | Why does the arrow carry both inputs? With just the original input, the model would still be starting the answer. With only “A” it would have no clue what the cat sat on. A useful explanation of the diagram. |
| [Look for that effect in an ordinary result](https://github.com/databiker/the-way-we-build/commit/8d9e480d29cdf8cac0819f4313ef88e796888083) | The last line of a meeting notice can shape the first word of a reply. The writer also noticed that the first word can shape the rest. |

**What review added.** The writer’s first example showed how changing the notice could turn “No” into “Yes.” The reader could explain that part. We asked the writer to make the other half of its own takeaway just as visible and consider what should stay fixed. The writer chose **from** and **to**. This took a review prompt. The work order stayed the same.

**Before we asked about mistakes**, four independent AI readers saw the same picture, then one version each. We asked what the prose added and invited an example of their own.

| Version | What its reader explained |
| --- | --- |
| Earlier rewrite | A model can correctly quote a false claim without checking it. |
| First rerun | Changing where someone left their keys can change the answer after the same opening words. |
| Second rerun before review | A Sunday exception at the bottom of an “Open daily” sign can change the first word of an answer. |
| Second rerun after review | A shop used to open at nine and now opens at ten. With that same notice, “It opens at…” points to ten and “It used to open at…” points to nine. |

**Then we asked about an error.** A train leaves at 8. A generated reminder says it leaves at 9 and proposes arriving at 8:45. All four readers explained how the mistaken 9 could shape the proposed arrival time. All four treated the 15-minute buffer as an assumption. None had spontaneously described an early mistake shaping a later detail. The follow-up produced a tie.

The final reader explained both effects and volunteered a new example of the second. The cat walkthrough still repeats some of the picture. These were AI readings of working drafts, one per version. The two pre-review reruns received light wording edits after the readings. No human readers participated, and the results cannot establish a learning gain.

## Tool results

**01.28 · What does the worker learn from a tool result?** · [Complete original](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/03-tools-and-agent-loop/04-what-does-the-worker-learn-from-a-tool-result/README.md) · [Research](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/03-tools-and-agent-loop/04-what-does-the-worker-learn-from-a-tool-result/research.md)

<details>
<summary><strong>Before</strong> · Read the original with its picture</summary>

You ask an AI worker to check whether `note.txt` fits a 30-word limit. It requests a word count. What can it conclude when the tool returns?

A **tool result** supplies an observation the model can use for its next step. The **runtime**, the coordinating software around the model, captures the output and returns it as context. Here, “learns” means receiving information for the current task. The model still has to interpret that information against your goal. [How a harness returns results](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

![Three alternative returns for counting words in note.txt: a successful measurement of 42 words supports 42 greater than 30, an error says File not found and leaves the count unknown, and missing output provides no count. Each result points to what the model can conclude.](../../book/01-the-worker/03-tools-and-agent-loop/04-what-does-the-worker-learn-from-a-tool-result/01.28-tool-result.png)

Read the task ribbon first: the note must contain **at most 30 words**. The three panels show alternative returns for the same request, not three calls made in order. These are constructed examples, not a recorded session or an installed word-count tool. `success` and `words` are simplified labels; actual tools package their output differently. For example, the Model Context Protocol (MCP), a standard for connecting tools, supports both content and structured values in results. [Tool result formats](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool-result)

In **Measured**, the returned ticket says `success: true` and `words: 42`. The operation completed successfully, but the note is over the limit: **42 > 30**. A green success flag alone could not answer the user's question. It is the count, compared with the requirement, that supports the conclusion. The illustrated counter stands for software measuring the file, not the model guessing its length.

In **Error**, the result says “File not found.” That is useful feedback about this attempt, but it supplies no word count. The model should keep the count unknown and check the requested path or ask where the file is. It should not report zero words or invent a successful check. MCP distinguishes execution errors from normal output and recommends returning error details so the model can adjust its next action. [Error handling](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)

In **Missing output**, no count is available. An absent count is not a measurement of zero. It also does not, by itself, identify a failure: a call might still be running, its output might be hidden, or that tool might intentionally return nothing on success. Inspect the call's completion state and full result, then its documented output format. A returned `words: 0` would be a different observation. In VS Code's Copilot sessions, expand a tool call to inspect its inputs and output. [Review calls and results](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

Before relying on a measurement, check **what was measured**. Did this result belong to the call for `note.txt`, and was it measured after the latest edit? A count of another file or an earlier version cannot establish the current note's length. Tools can also be wrong; a returned value is evidence to assess, not a guarantee. For an important check, inspect the file and confirm the result independently using the agreed counting rule.

Try reading the picture with the number changed to 28. Which conclusion changes? “Over the limit” becomes “Within the limit.” The error and missing-output panels still leave the count unknown. This is a reading exercise; no software setup or execution is required.

**A result tells you what came back. Compare that evidence with the goal before claiming the task succeeded.**

</details>

### After

You ask an AI worker whether `note.txt` fits a 30-word limit. The counter reports **success**. The note is **12 words too long**.

![Three alternative returns for counting words in note.txt: a successful measurement of 42 words supports 42 greater than 30, an error says File not found and leaves the count unknown, and missing output provides no count. Each result points to what the model can conclude.](../../book/01-the-worker/03-tools-and-agent-loop/04-what-does-the-worker-learn-from-a-tool-result/01.28-tool-result.png)

Both statements are true. The counter's job was to measure the note. It returned 42. Your question was whether that number was at most 30.

A **tool result** is what comes back from a call. The **runtime**, the software coordinating the work, passes that result to the model as context for its next step. That's what the worker learns here. [How a result reaches the model](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

The picture shows three alternatives for one request. Only the ticket on the left supplies a count. The other two leave the length unknown for different reasons.

- **File not found.** The worker has a clue. Check the path or ask where the file is. [How tools report errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)
- **No count returned.** You can see digits on the machine, but the worker only gets what lands in the tray. Here the tray is empty. Check whether the call finished, expand the full result and look up what the tool normally returns. Some tools finish silently. An explicit `words: 0` would be a measurement. [Inspect a call in VS Code](https://code.visualstudio.com/docs/agents/run/tools#review-tool-calls-and-results)

Now suppose you shorten the note. The old ticket still says 42. **What does it tell you about the edited note?**

It tells you how long the earlier version was. Count the saved `note.txt` again. If the new ticket says 28, the note fits, even though both tickets say `success: true`. Even a fresh count can be wrong. For an important check, match the ticket to the call for the right file and version, then verify the count independently using the agreed rule.

The tickets are invented for this illustration. Tools can return text or structured values, and the labels vary. [Tool result formats](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool-result)

### What to weigh

**What changed.** The original already has an unusually good comparison. A tool can succeed at measuring a note that fails the limit. We kept it. Borrowing [the second question from Cosmic Notes](../editorial-references.md#two-pages-seem-to-teach-the-same-thing), we ask whether the same ticket can still be trusted after an edit. The [Wizard Zines example](../editorial-references.md#the-reader-knows-the-term-but-misses-the-consequence) suggested putting the next action beside each kind of return.

**Where it fits.** [Tool discovery](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/03-tools-and-agent-loop/03-how-does-a-worker-discover-available-tools/README.md) ends before a file has been read. This page asks what evidence came back. [From model to agent](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/03-tools-and-agent-loop/05-from-model-to-agent/README.md) can use that judgment to explain why the agent takes another action.

**Editorial call.** Keep the original picture and its central comparison. Try the edit and recount. The new opening gives away the arithmetic, so the original may be better if you want the reader to solve that part first.

## Prompt examples

**01.35 · When should we provide an example?** · [Complete original](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/04-working-with-an-agent/03-when-should-we-provide-an-example/README.md) · [Research](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/04-working-with-an-agent/03-when-should-we-provide-an-example/research.md)

<details>
<summary><strong>Before</strong> · Read the original with its picture</summary>

Provide an **example** when it makes an important expectation easier to understand: the shape of an answer, its tone, or what should happen to a particular input. A written rule says what applies generally; an input paired with its desired output makes that rule concrete. GitHub's prompting guidance recommends examples of inputs and outputs to help Copilot understand a request. [Give examples](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#give-examples)

![A rule says to greet using the full saved name. Two illustrated papers contrast Maya Chen becoming Hello, Maya Chen! with a rejected Hello, Maya! that drops Chen. A separate card checks Amina Noor Patel against the expected full greeting. The scroll says: Show the pattern. Check beyond it.](../../book/01-the-worker/04-working-with-an-agent/03-when-should-we-provide-an-example/01.35-provide-example.png)

Return to the greeting from [the clear-outcome guide](../../book/01-the-worker/04-working-with-an-agent/01-what-makes-an-outcome-clear/README.md). The rule sheet says “Greet using the full saved name.” On the left, `Maya Chen` becomes `Hello, Maya Chen!`. Both parts of the saved name remain visible. The example also makes the comma, space and exclamation mark explicit, if that exact format matters to the task.

The right-hand paper shows a **counterexample**: a result to reject. It uses the same saved name but drops `Chen`. Labelling it “reject” and saying why matters; an unexplained bad output leaves the worker to guess whether to copy or avoid it. This paired comparison isolates the important difference without needing a longer description of “full.”

In a request, the rule and examples could read:

> In the greeting, show the full saved name, preserving its spelling and order. Keep stored names unchanged. For saved name `Maya Chen`, the greeting should be `Hello, Maya Chen!`. Reject `Hello, Maya!` for that input because it drops part of the saved name. Apply the rule to other names too; do not hard-code this example's name.

The example supplements the outcome and its constraints. It does not replace them. `Hello, Maya!` is correct when the saved name is simply `Maya`; the counterexample rejects a particular input/output pair, not that greeting in every situation.

Models can use patterns supplied in the prompt. You may hear this called **few-shot prompting** when a prompt includes a few demonstrations. Choose examples that represent the variations that matter to your task, rather than many near-identical copies. No fixed number guarantees success. For an ordinary request that is already clear, an extra example may add little. [Examples in prompts](https://developers.openai.com/api/docs/guides/prompt-engineering#few-shot-learning)

The lower card asks a different question: does the rule work beyond the demonstrated name? Its expected greeting keeps all three parts of `Amina Noor Patel`. A change that always prints `Hello, Maya Chen!`, or always keeps exactly two words, could match the target example and fail this case. Keep an additional expected result for your own comparison, then inspect what the agent or changed program actually produces. Also check a one-word name. Varied checks help reveal gaps that replaying one example would miss. [Checking varied cases](https://developers.openai.com/api/docs/guides/evaluation-best-practices#handle-edge-cases)

All pictured greetings are **expected results in a constructed example**, not outputs from an agent run. Passing these cases would still leave other requirements to check, including unchanged stored names. If a saved name can be blank, the pictured examples do not decide the greeting. Agree on that behavior or leave it outside the assignment; do not invent a rule from the sample names. Later guides show how to inspect edits and check actual results.

**Provide an example when it clarifies the intended pattern. State the rule, label what to avoid, and check beyond the example.**

</details>

### After

Would you accept `Hello, Maya!`?

![A rule says to greet using the full saved name. Two illustrated papers contrast Maya Chen becoming Hello, Maya Chen! with a rejected Hello, Maya! that drops Chen. A separate card checks Amina Noor Patel against the expected full greeting. The scroll says: Show the pattern. Check beyond it.](../../book/01-the-worker/04-working-with-an-agent/03-when-should-we-provide-an-example/01.35-provide-example.png)

Look at the saved name on the right-hand card. It's `Maya Chen`, so the greeting drops `Chen`. If the saved name were simply `Maya`, that very same greeting would be exactly right.

**Give an example when two people could read your request and picture different results.** It can settle a question of tone, format or what to do with a particular input. For a greeting, “use the full name” leaves the punctuation open. Pairing a saved name with the greeting shows both the name to keep and the format you want. [Using examples with Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#give-examples)

Here's a request you could give an agent.

> Greet each person using their full saved name. Preserve spelling and order. Leave stored names unchanged.
>
> For `Maya Chen`, show `Hello, Maya Chen!`. Reject `Hello, Maya!` for this input because it drops `Chen`.

That last line gives a **counterexample**. Saying why you rejected it tells the agent what to avoid. If the rule is already clear, you can skip the examples. Giving a few demonstrations in the prompt is called **few-shot prompting**. Choose cases that show useful differences. No particular number guarantees success. [Examples in prompts](https://developers.openai.com/api/docs/guides/prompt-engineering#few-shot-learning)

There's a reason to keep the bottom card out of that request. A program that always takes the first two words would get `Maya Chen` exactly right. What would it do to `Amina Noor Patel`?

It would drop `Patel`. Keep `Hello, Amina Noor Patel!` as an answer you expect, then compare it with what the program actually displays. Try the one-word name too. The picture shows what we expect to see. We haven’t run a program here. [Checking varied cases](https://developers.openai.com/api/docs/guides/evaluation-best-practices#handle-edge-cases)

You still need to check that the stored names stayed intact. And if the name is blank, the examples leave a decision open. Ask what should happen before adding a rule for it.

**Show one case to explain what you mean. Save a different one to see whether the rule holds.**

### What to weigh

**What changed.** The original explains the red cross and later qualifies it. The revision holds `Hello, Maya!` still and changes the saved name, borrowing [Red Blob Games' comparison](../editorial-references.md#either-answer-looks-reasonable). Both versions use the bottom card. The revision asks the reader to predict the two-word shortcut’s failure before explaining it.

**Where it fits.** [Clear outcomes](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/04-working-with-an-agent/01-what-makes-an-outcome-clear/README.md) already compares Maya and Maya Chen. [Writing a prompt](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/04-working-with-an-agent/02-what-makes-a-useful-prompt/README.md) asks what to do if words still leave room for doubt. This page separates the case you show the agent from the case you save to check its work. [Copilot](https://github.com/databiker/the-way-we-build/blob/dd8567ed220ac048cc761abcc38661ec256bc62d/book/01-the-worker/04-working-with-an-agent/04-meet-github-copilot/README.md) introduces the environment where you can do that.

**Editorial call.** Try the new opening. It asks for a judgment the reader cannot make from the greeting alone. The original gives more explicit advice about hard-coding the sample. Keep that warning if readers take the sample as the whole task.

## Reader check

**Original comparison.** The inference revision below is the one under **Earlier rewrite**. See [the rerun evidence](#what-the-reruns-showed) for the later test.

Two independent AI readers each saw one set of three pages with the actual artwork. They received the same questions, with no editorial notes or access to the other version. These are paraphrases of their answers. **No human readers participated.** Each version had one reader, so differences in what they noticed are clues for editing, not evidence of a learning gain.

| Question | Original reader | Revision reader |
| --- | --- | --- |
| After `A`, what goes into the next prediction? What changes if the cat sat on a chair? | Identified the original sentence, question, instructions and `A`. The input can change the answer while weights stay fixed. Nearly missed the period. | Identified the same inputs and fixed weights. Noticed the period as another step and used the text to distinguish punctuation from stopping. |
| An old count says 28. After an edit no count comes back. Can you report success? | Only the old note is known to fit. Inspect the call and get a fresh measurement. | Same conclusion. Check completion, output and expected format, then recount the current file. |
| Is `Hello, Jo!` right? How could you catch a two-word cutoff? | Asked for the saved name. Tried `Jo Ann Lee` and predicted the loss of `Lee`. | Required `Jo` to be the whole name. Tried `Jo Lin Santos`, predicted the loss of `Santos` and proposed checking storage too. |

Both readers could answer all three questions. Both hesitated over the visible digits on the counter above the empty tray. The revised copy now directs attention to what reached the worker. We also clarified where to look on the greeting card, who stops generation and why even a fresh count needs checking. These edits followed the first reading.

**A useful human check.** Give a reader the greeting page and a new task. Ask which example they would put in the prompt, which one they would keep back and what mistake it might catch. A reader who can repeat the greeting but cannot choose a different test case has missed the point.
