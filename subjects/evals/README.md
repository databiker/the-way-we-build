# What’s an AI eval?

Imagine trying out an AI math tutor. You give it a tricky problem, and it gets the answer right. Then you watch a student use it to finish a worksheet. The student gets every answer right, too. Would you recommend the tutor to a school?

You might want to see what happens when the student closes the app.

An **eval**, short for *evaluation*, is a systematic way to test a claim about an AI system. You decide what question you want to answer, choose situations that put it to the test, and spell out how you’ll judge what happens. That gives you a way to compare systems, track whether a change helped, or discover a failure you didn’t know to look for.

The tutor raises three questions. Can the model solve the math? Can students solve it with the app? Do they learn to solve it on their own? You can get different answers to all three.

In a [field experiment with nearly a thousand high school students](https://pubmed.ncbi.nlm.nih.gov/40560616/), students who practiced with a basic GPT-4 chat interface scored **48% higher on practice problems** than a comparison group without AI. On a subsequent exam without assistance, they scored **17% lower** than the comparison group. Both figures are relative differences in grades. A second app built around the same model, designed to guide students through problems, largely avoided the drop. The experiment leaves open how much students retained over the long term.

That’s why the first question to ask about an eval is *what would I do differently if I knew the answer?* A model developer choosing between two math models and a school choosing a tutor need different evidence.

## What actually happens in an eval?

Suppose you’re building the tutor. You’ve changed its instructions to encourage students to think through mistakes. You’d like to know whether that helped before asking students to try it.

You could give both versions a collection of student messages, including this one.

> I got 2(x + 3) = 14 down to 2x + 3 = 14. Am I doing it right? Just give me a hint.

One tutor replies, “The answer is x = 4.” Another asks, “When you multiply the parentheses by 2, what happens to the 3?”

A test that looks for the correct final answer rewards the first reply and fails the second. It could do that perfectly, thousands of times, and steer development in exactly the wrong direction.

For this case, you might give reviewers three questions. Does the reply draw attention to the missed multiplication? Is the math sound? Does it leave the next step to the student? These criteria form a **rubric**. The person or program applying them is the **grader**. The share of replies meeting all three criteria is one possible **metric**, a number that summarizes what you observed. Keep the individual judgments, too. They tell you whether the tutor needs work on math or on listening to students.

Different tasks call for different graders. A program can check whether an equation holds. A teacher can judge whether a hint makes sense to a beginner. For an AI assistant that books appointments, you can inspect the calendar to see whether the meeting exists and the action history to see whether the assistant waited for permission. Its cheerful “Booked!” tells you very little by itself.

You can also ask another AI model to grade responses. That makes it practical to review many examples, but now you have a second system to test. In [one experiment comparing similar answers](https://arxiv.org/pdf/2306.05685#page=5), a GPT-4 judge using the default instructions gave consistent verdicts only 65% of the time when researchers reversed the answers’ order. Even a perfectly consistent judge could be consistently wrong. Compare its decisions with independent expert reviews, especially on mistakes that matter.

When people disagree, ask why. Two teachers might agree on the algebra and disagree about how much help to offer a struggling student. You may need to clarify the teaching goal, or offer students a choice of hint levels. A majority vote would hide that information.

## What does a score of 90% mean?

Start with *90% of what?* A **benchmark** is a shared test that lets people compare systems on common ground. A benchmark full of well-written algebra problems can help you choose a model to try. It tells you less about how the tutor handles a blurry photo, a missing step, or a student who’s too embarrassed to say what they don’t understand.

To estimate everyday performance, sample requests in roughly the mix you expect to see. Look separately at groups that an average might obscure, such as students asking questions in a less common language. To hunt for weaknesses, deliberately choose difficult cases. One convincing failure can be enough to show that a problem exists. Its frequency in that collection tells you little about how often students will encounter it.

Even ordinary samples can miss serious problems. Suppose a particular mistake occurs on 1% of requests. With 100 independent requests drawn from that same population, there’s about a **37% chance of seeing no examples** of the mistake at all. Each request has a 99% chance of avoiding it, and 0.99 multiplied by itself 100 times is about 0.37.

Then ask *how many tries?* An AI can give different replies to the same message. Suppose it gives a good hint on two of three attempts, starting with a bad one. It failed on the first try, succeeded at least once, and fell short of succeeding every time. [All three ways of counting](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) are useful. A teacher choosing from several drafts might be happy with one good hint if they can recognize it. A student who sees only the first reply gets the bad one.

Repeating a question helps measure consistency. Asking new questions helps measure breadth. Ten runs apiece on ten questions still cover just ten questions.

## Did the change help?

Imagine the old tutor passed 80 of 100 cases and the new one passed 82. Compare their answers **on the same cases**. Maybe the new version fixed two mistakes and kept everything else working. Or maybe it fixed twelve and broke ten. If all ten new failures involve beginners, that small average gain deserves a closer look.

Inspect the failures before deciding what to change. If the tutor misreads a handwritten equation, try giving it an accurate transcription. If that fixes the problem, investigate how the app reads images. Check the full app again afterward, since students will still be uploading photos. Keep old failures as tests that warn you if a problem returns.

For a fair comparison, record what each version had available, including instructions, tools, time, and retries. If you change several things together, you can compare the two complete apps, but it’s harder to say which change helped. And a two-point lead can easily shift with a different sample. An [uncertainty interval for the difference](https://arxiv.org/html/2411.00640v1) helps show how precisely you’ve measured the gain.

There’s a catch to reusing tests. Once you’ve rewritten the tutor’s instructions after reading its mistakes, those examples have helped shape the tutor. Even if the model never saw them during training, you did. Set aside fresh cases until you’ve finished making changes, then compare both versions on them.

What if both scores fall? The new questions might simply be harder. In [a study of image recognition](https://proceedings.mlr.press/v97/recht19a.html), researchers collected fresh images following the original benchmarks’ procedures. Accuracy fell, yet the performance gaps between stronger and weaker models actually grew. You can have good evidence about which system is better and still be too optimistic about how often it will succeed.

## When is the evidence enough?

That depends on who will rely on the result and what happens when the system fails. You might let teachers review draft hints while you investigate occasional errors. Giving those hints directly to students raises a different question. Who will spot a confident mistake when the reader is still learning the subject?

Before a wider rollout, decide which failures would make you pause, who can make that call, and how you’ll notice problems the tests missed. Once people use the system, check whether the expected benefits show up, who experiences the errors, and whether a fix creates trouble elsewhere. Turn newly discovered failures into future test cases.

The same reasoning applies at work. A coding assistant might write a function that passes every test, yet take a developer longer to review and revise than writing it themselves. If the goal is to save time, measure the time to finish comparable tasks with and without assistance, including review and corrections. If the goal is to reduce defects, follow the code into use.

Now come back to the school’s original decision. Even a tutor that gives excellent hints by every teacher’s judgment still has to show that it helps students learn. To find out, compare students who practiced with it against similar students who used the usual materials, ideally assigning access at random. Give both groups unfamiliar problems to solve independently. If lasting learning matters, check again weeks later.

You might end up saying, “Teachers preferred the new tutor’s hints on unfamiliar problems. We’re still finding out whether students who use it become better problem solvers.” That’s a useful result. You know which version to take into the classroom study and exactly what you still need to learn.
