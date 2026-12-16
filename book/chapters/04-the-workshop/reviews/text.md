# Chapter 4 · Text review

Two separate model sessions checked the chapter against [the original reader question](https://github.com/databiker/the-way-we-build/issues/396). We’ve shortened local paths and linked the documentation directly. We retained the [first illustrated draft](https://github.com/databiker/the-way-we-build/tree/b0d513703df88a2317e761c7098f165d0511d723/book/chapters/04-the-workshop) and the [revision after reading](https://github.com/databiker/the-way-we-build/tree/ac37b4aa7f309834830ea4ae779cb44c726f3171/book/chapters/04-the-workshop).

## Technical review

*Independently check the technical content in the chapter and its three SVG figures against primary sources and actual local evidence. Reopen the pivotal linked GitHub/Microsoft docs using web search. Run replay.py here, compare results.txt, check assumptions, transformations, alternative explanations and the boundary of the evidence. Report ACCEPT, REVISE or BLOCKED for technical accuracy in up to 200 words with concrete evidence, access and remaining limits.*

> **REVISE** — Three small corrections.
>
> - `workshop-trip.svg` and README line 53 should say the CLI sends *tool descriptions*. The reader runs locally. GitHub distinguishes [tool definitions in context](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) from [execution by the CLI](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop).
> - At line 61, qualify Auto with “where offered.” GitHub’s [command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) lists Auto, while its [CLI guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model) describes Copilot Fusion, which can select multiple models for one response.
> - Line 168 points to `record.md`, which currently lacks replay instructions and results. Link `replay.py` and `results.txt` directly.
>
> I inspected all three SVGs. The folder comparison and verification branches match the code. Running `python3 -B replay.py` reproduced `results.txt` byte for byte, including three verified and five unverified cases. Independently changing only status, path, or quote also caused rejection.
>
> [Microsoft confirms training](https://microsoft.ai/pdf/MAI-Code-2-And-MAI-Code-2-Flash-Model-Card.pdf). GitHub confirms [eligible CLI access](https://github.blog/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/) and [Azure AI Foundry hosting in GitHub’s tenant](https://docs.github.com/en/copilot/reference/ai-models/model-hosting#microsoft-models).
>
> Copilot CLI was absent locally. The replay tests trusted fixed files. Automatic inclusion, prior conversation, and shortened tool results remain plausible alternatives in live sessions.

*Recheck your three findings against the current manuscript, workshop-trip.svg and production record. Include the final step of the diagram. Report ACCEPT, REVISE or BLOCKED in up to 100 words.*

> **ACCEPT.** All three findings are resolved. The manuscript and diagram specify tool descriptions, Auto is qualified by availability, and the production record now links the replay and results with instructions. I confirmed the SVG and rendered PNG end with Copilot CLI displaying `# The Way We Build` in the local terminal. The replay again matched `results.txt` byte for byte. The record clearly distinguishes the local checks from the illustrative Copilot session and model comparisons.

*At local candidate b65b350 only page 8, its matching record and the replay/results changed to explain linking a citation. Check these changes and rerun the updated program. Give a scoped technical verdict and evidence in up to 85 words.*

> **ACCEPT for the citation changes at `b65b350`.** The updated replay matched `results.txt` byte for byte. Of eight cases, three verified. Identical headings passed for read 1 and failed for read 6 because the program checks the cited record’s path. Failed read 5 and nonexistent read 7 also failed. The record correctly limits the demonstration to fixed, trusted files and makes no claim about what caused a model’s answer. The commit also changes page 2’s takeaway in `page-design.json`.

## Editorial review

*Independently review the prose as an editor, including its captions. First identify the question this chapter answers. Then check it against the original question, the root purpose and the last teaching page of Chapter 3. Does it leave out an important causal step, or let the example displace the explanation? Report ACCEPT, REVISE or BLOCKED for the prose, with specific findings and scope in up to 170 words.*

> **Question** — When we use someone else’s coding agent, who decides what the model sees, what it can do and where the work runs? Which choices can we change?
>
> **ACCEPT** for the prose and captions. Chapter 4 answers #396 and picks up Chapter 3’s closing question. The round trip distinguishes GitHub’s product and local harness from Microsoft’s model and hosting service. It follows the request through permission, execution and the return of evidence to the model. The caption makes clear that a local read can send file contents to the cloud.
>
> The README example earns its space. An instruction can supply the answer before the model requests a read, and conversation history can give a replacement model an advantage. Both explain why a correct answer alone tells us little about what caused it. The duplicate-title test then shows where to enforce a dependable check while leaving judgment to a reader. I found no missing causal step. Artwork and independent product verification were outside this review.

*Please recheck the updated prose, including the first diagram’s alt text, Auto qualification, source links and nine bits of owl dialogue in page-design.json, for editorial fit. Report ACCEPT, REVISE or BLOCKED in up to 80 words.*

> **ACCEPT.** The first diagram’s alt text correctly distinguishes tool descriptions from local execution. Auto’s qualification avoids assuming universal availability. The source links separate the reproducible checks from the illustrative Copilot exchange. All nine owl lines fit the chapter’s voice. One optional polish for page two, where the apron lies on the bench, is “Swap the brain. Do we need a new apron?”

*Check the revised page 8 at local candidate b65b350 against the chapter and the updated results. The page 2 owl also takes your suggested wording. Report your final editorial verdict on the changes in up to 70 words.*

> **ACCEPT** for page 8. The numbered reads build on Chapter 3 and match the results. Read 1 verifies the title, while read 6 fails because it cites a different file with identical text. One correction for page 2 — `b65b350` reverted the suggested owl line. Restore “Swap the brain. Do we need a new apron?” to match the apron resting on the bench.

We restored the exact line used in the first illustrated candidate. The two [page designs](../page-design.json) differ only in the manuscript digest. The final replay, prose and results match the citation retest.
