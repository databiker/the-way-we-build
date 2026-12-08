# Why can a model sound right and still be wrong?

**Guide ID:** 01.16

**Status:** Illustrated draft

![Learned patterns and a question feed a model reply claiming the nightly refresh starts at 02:00 UTC to avoid busy hours, although the decision record was not supplied. An approved current decision record D-07 states 04:00 UTC. A magnifier compares the conflicting times and prompts the reader to check the record or keep the answer unverified.](01.16-sound-right-still-wrong.png)

A language model can write a clear, confident sentence without establishing that it is true. A plausible but false or unsupported factual claim is commonly called a **hallucination**. The model has learned useful knowledge and patterns of language; generating an answer from those patterns and the supplied information does not itself verify every claim. [Training and factuality](https://arxiv.org/abs/2303.08774v6) · [Hallucination and its causes](https://arxiv.org/html/2509.04664v1#S1)

In the picture's synthetic example, you ask what time the project chose for its nightly refresh. The model replies “02:00 UTC” and adds a reasonable-sounding explanation. But the decision record was not supplied. Knowing a typical quiet hour cannot establish what this project agreed. The approved current record says **04:00 UTC**. Both the asserted time and its rationale need evidence; fluency supplies neither.

Why answer so confidently? Learning statistical regularities can leave gaps about particular facts. Training and evaluation can also favor guessing: if an uncertain answer earns the same score as a wrong answer, a lucky guess has an advantage. That helps explain why polished falsehoods can persist; it does not mean every model always guesses. [Kalai et al., §§1.1–1.2](https://arxiv.org/html/2509.04664v1#S1.SS1)

Missing information is only one route to error. A model can also fail to apply information it has. Supplying the record helps, but the resulting answer still needs checking. [Evidence from controlled tasks](https://aclanthology.org/2026.findings-emnlp.2092.pdf)

For an important project claim, open the authoritative record and check the exact statement, its approval status and whether it applies to the current project. Here, that comparison corrects the planned start time to 04:00 UTC; it says nothing about whether the refresh actually ran. If the record is unavailable, request it and keep the time unverified. A repeated answer or a source title generated in the reply is not independent confirmation—open the source and inspect what it supports.

**Fluency is not evidence. Check important claims before using them.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next guide](../07-what-can-a-model-see-and-produce/README.md)
