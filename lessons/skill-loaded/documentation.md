# From a skill to a supported answer

A coding agent combines a language model with software that can act on its requests. A model takes information and produces a response. That response can be a request to use a tool. The software around the model is its harness. It supplies information, manages access to tools and can bring results back for another response. The harness can supply the name of a tool, what it does and which inputs it accepts. The model may ask to look something up. The tool performs the search when the software allows it.

Context is the information the model can use for a particular response. Loading a skill makes a procedure available in that context. Searching can supply facts the procedure calls for. Neither event establishes which facts were used.

## Read a skill from the outside in

A skill is a folder containing a text file called `SKILL.md`. Its name and description help the agent choose it before reading the full instructions. The body describes what to do. Supporting files or scripts can stay in the folder until needed. This staged approach is called progressive disclosure. The [format](https://agentskills.io/client-implementation/adding-skills-support) allows different ways to supply information, including an agent reading the file or an application inserting the text. [GitHub](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations#agent-skills) documents the role of the name and description.

In [Microsoft’s public file](https://github.com/MicrosoftDocs/mcp/blob/main/skills/microsoft-code-reference/SKILL.md), the name is `microsoft-code-reference`. The description covers code review involving Microsoft programming interfaces. Its table points to `microsoft_docs_search` for looking up methods or classes. Microsoft Learn exposes that operation through a [separate connection](https://learn.microsoft.com/en-us/training/support/mcp-developer-reference). The procedure can recommend a search even when the tool is unavailable.

## Trace the decision

The recorded activity shows a load followed by a documentation search about a Fabric notebook command. The public procedure offers a plausible reason to check official documentation. The order alone cannot identify the cause. Another active instruction or the model’s own selection from the available tools could explain the search. The public and installed versions may differ. A result must reach a model before it can inform a later response. A visible query does not reveal the exact information sent back or whether it changed the answer.

A notebook is a document with sections of code you can run. A variable is a name given to a value. According to [Fabric’s reference-run instructions](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook#reference-run-a-notebook), a notebook can use variables defined by another notebook it runs with `%run`. That explains why the second file matters. To establish which value was actually used, check the definitions, any later reassignment and evidence from that run. The public documentation establishes the general capability. The original activity excerpt alone cannot establish even that rule without a supporting source.

## Engineer the next run

When you see a load event, look for the next observable result. If the instructions are missing, inspect the description and whether the skill is available. If the search cannot run, check the tool and its permissions. If the search ran, inspect what came back and decide exactly what that passage supports. A missing entry may reflect an incomplete view.

State which evidence must accompany each type of claim. Keep that requirement in the shared procedure for recurring work. Put the particular question and source names in the work order, the request for this run. A check can flag an absent source. Someone still needs to judge whether the source answers the question. That is a choice about how the work gets done. Designing which information arrives before a decision is context engineering. Changing the software that supplies tools or checks results is harness engineering.

Compare independent runs with the same tasks and available tools, changing one instruction. Count supported answers, unsupported ones and justified requests for evidence. Include a case where the source cannot answer the question. Count the decisions rather than the searches. A single success leaves reliability unknown.

[Evidence and limits](research.md) · [How the results fit together](synthesis.md)
