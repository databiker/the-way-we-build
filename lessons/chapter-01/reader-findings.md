# What does Chapter 1 still need?

**Keep the opening. Make the choice usable.** The reader knew when to try another model and when to give the current one more information. They also volunteered the best question for our next test.

> If I opened the menu tomorrow and saw several unfamiliar names, I’d still need help spotting which one to try for deeper reasoning.

That sentence came from the [opening reader](01-model-choice/illustrated-lesson/lesson-reader.md). None of the 17 checks required choosing from an unfamiliar menu.

## Where to spend the next edit

1. **Page 3 · Can I choose a name?** The reader could identify a job that called for deeper reasoning. Give someone the page and a menu with unfamiliar names. Ask them to pick one and show how they decided. The [website margin](../../site/storybook.json) and [controls reference](where-to-look.md) already point to a comparison by task. These aids came after the trial. If the reader misses them, move that direction beside the choice in the main text.
2. **Page 6 · Where am I starting?** This is the clearest recurring wording issue. The [chapter reader](full-reader.md#where-i-paused) pictured the folders twice, a difficulty also seen in [earlier drafts](earlier/). Put both paths beside the first retry. From inside June, use `rules.txt`. From one level above it, use `June/rules.txt`. The same file has two paths depending on where you start. The reader understood this later, at the warning about looking inside June twice.
3. **Pages 3–4 · Why am I back at the box?** The chapter reader briefly thought another lesson had started. The question about *our* report made the connection clear later. The web margin now explains the return to the app. Try that version first. If the pause persists, bring the reader’s next question forward. “I’ve chosen a model. How do I know which of my files it can use?”

Keep the explanation of how a reply grows. The chapter reader followed “open” into the next prediction. The [opening reader’s follow-up answers](01-model-choice/reviews/application.md) show the payoff. When an important fact was missing, they supplied it and kept the same model. When that fact was present every time and the mistake persisted, they tried another model on the same evidence. They checked the answer themselves and considered time, credits and corrections across attempts.

## What became of the original nine misses?

The [original grade](01-model-choice/reviews/grading.json) recorded 8 of 17. A separate grader examined the [same questions](01-model-choice/reviews/evals.json) and responses without seeing those verdicts. All eight original successes still had support. Of the other nine, five showed the intended behavior, three answered part of the question and one stayed open. The table links by number to the [judgments and exact quotations](01-model-choice/reviews/diagnosis.json).

| Check | Evidence | What the reader actually showed |
| --- | --- | --- |
| 1.2 | Untested | Mentioned many numbers while explaining training. A free retelling left open what LLM stands for and what makes one large. |
| 1.3 | Partial | Explained how adjusting numbers helps prediction. Did that explain how the model handles a sentence it has never encountered? The prompt never asked. |
| 2.1 | Demonstrated, already known | Matched GPT, Claude and Gemini to their developers. |
| 2.2 | Partial | Read Claude Sonnet, identified siblings and rejected ranking across companies by version number. Left the reasons for variants and independent numbering implicit. |
| 2.4 | Demonstrated | Checked the specific reply and the returned passage separately. Earlier they had explained why a model name tells them little about what it saw. |
| 2.7 | Demonstrated | Predicted a different answer after adding a missing fact. The same reader had already explained that training stays fixed. |
| 3.2 | Demonstrated, already known | Checked both the cancellation and the availability of each person, arriving at Sunday with Jo and Kim. |
| 3.3 | Partial | Counted credits across retries and weighed time saved. The weekly value question left open how input and output rates and token counts determine the bill. |
| 3.4 | Demonstrated, already known, test mismatch | Defined success in advance and compared the same typical jobs under the same conditions. The key required several schedules. The question asked about a typical week. |

The 13 demonstrated checks include six the reader attributed to the lesson, three to prior knowledge, one to both and three of unclear origin. They are evidence of performance. Without a baseline we cannot measure how much the chapter taught.

## What to change in the test

- Keep the first retelling open. If the acronym, size, generalization, release numbering or token charges matter, ask about each directly after the retelling. Keep the author from expanding the chapter to chase an omission. The text already addresses these points.
- Test the decision that prompted the book question. Ask the next reader to choose from unfamiliar names on a new task, justify the choice and say what would cause them to change it. Accept a fair comparison on representative work. Keep familiarity separate from correctness.
- Ask which copy the starting folder points to. Test access limits separately. A bare permission error also leaves open where a read stopped. Give an explicit declined approval when testing whether the tool ran.

## How far the evidence goes

| Reading | Original binary result | Demonstrated | Partial | Untested | Explicit misconception |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Model choice](01-model-choice/reviews/diagnosis.json) | 8/17 | 13 | 3 | 1 | 0 |
| [Window](01-window/reviews/diagnosis.json) | 5/6 | 6 | 0 | 0 | 0 |
| [Copilot](02-copilot/reviews/diagnosis.json) | 5/5 | 5 | 0 | 0 | 0 |
| [Agent](03-agent/reviews/diagnosis.json) | 6/6 | 6 | 0 | 0 | 0 |
| [Harness](05-harness/reviews/diagnosis.json) | 6/6 | 6 | 0 | 0 | 0 |
| [Settings](06-settings/reviews/diagnosis.json) | 7/7 | 7 | 0 | 0 | 0 |
| **Six individual readings** | **37/47** | **43** | **3** | **1** | **0** |
| [Separate whole-chapter trial](integration-diagnosis.json) | 7/7 | 7 | 0 | 0 | 0 |

The other changed judgment accepted “message box” plus the description of its settings as identifying where a message goes. The whole-chapter trial tested returning to a file, checking a current rule and handling a denied read. It cannot answer whether a reader could choose a model from an unfamiliar menu.

Four independent AI graders reviewed the seven saved trials from [#436 at f5066b3](https://github.com/databiker/the-way-we-build/tree/f5066b3068d8e37649067827c66245d82885f047/lessons/chapter-01/). Each trial contains three answers from the same AI reader. The text, illustrations, prompts, criteria and 21 answers stayed fixed. No new readers participated. The [original review](reading.md) remains available. Any improvement in the tally comes from how the same evidence was interpreted. Human usability remains untested.

To inspect the evidence, run `python3 scripts/reader_review.py lessons/chapter-01/01-model-choice report` or use `lessons/chapter-01` for the whole-chapter trial. The [evaluation guide](../../.github/skills/create-lesson/reader-evidence.md) explains the distinctions.
