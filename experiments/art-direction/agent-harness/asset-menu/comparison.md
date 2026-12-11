# Selecting individual references

| Sheet alone | Individual assets |
|---|---|
| ![Sheet-only run](../sheet-only/one-sentence.png) | ![Selected asset run](menu.png) |

The creative agent selected three original assets from the design menu at 934126f38cf5a536a7073fd8649fca9d279fefaa. The image generator received the selected artwork. The subject research and assertion-trace direction matched the previous run. Only the wording identifying the attached artwork changed. One render per condition, no fixed seed.

- [characters/robot.png](https://github.com/databiker/the-way-we-build/blob/934126f38cf5a536a7073fd8649fca9d279fefaa/design/characters/robot.png)
- [objects/apron.png](https://github.com/databiker/the-way-we-build/blob/934126f38cf5a536a7073fd8649fca9d279fefaa/design/objects/apron.png)
- [characters/owl-shelf-alert.png](https://github.com/databiker/the-way-we-build/blob/934126f38cf5a536a7073fd8649fca9d279fefaa/design/characters/owl-shelf-alert.png)

The alert owl retains its ear tufts, cream face, lantern, books, quill and ivy shelf. The robot wears the recognizable apron, but the page does not identify it as the harness. The repeated terminal assertion remains visible inside the next request. The architecture is presented mostly with text and boxes. The “Outputs (back to the model)” heading misleadingly groups a model reply or next tool request with evidence returned to the model.

## Exact prompt

Create an original finished portrait illustrated guide for The Way We Build titled “Anatomy of an Agent Harness”. Use the attached character and object references for visual language, recognizable objects, warm parchment, watercolor and ink, dark serif headings, blue lettering. Choose a readable composition that teaches the subject itself. Audience: engineers using GitHub Copilot in VS Code. Research: the model chooses a reply or requests a tool with arguments. The harness runs the session: it assembles each model request from relevant instructions, conversation state, available tool descriptions and selected results; the model sees what fits in that request. The harness tracks history and may summarize older rounds as the window fills. A tool being listed makes it selectable; the harness checks whether a requested call may execute, and obtains approval if required. An allowed tool runs in its execution environment. Its output or error is recorded and can become evidence in the next model request. The loop continues or finishes; cancellation and limits can end a run. Copilot supplies the runtime, loop and extension points. A project team can supply instructions, skills, hook scripts and external tools via MCP subject to user or organization settings. Concrete case: the model requests a test run, the terminal returns a failing assertion, and the model can use it to choose the next edit. Sources: VS Code, Understand agent harnesses; Use tools with agents; The Coding Harness Behind GitHub Copilot in VS Code. Use accurate, economical labels and no fictional UI.
trace the failing assertion from the terminal into the next model request.

## Adding one completed illustration

| Three individual assets | Same assets plus Anatomy of Context Engineering |
|---|---|
| ![Asset menu](menu.png) | ![Asset menu plus one finished guide](menu-plus-guide.png) |

The prompt was identical. The single added reference was design/references/anatomy-of-context-engineering.png at the same reference revision. One independent render per condition. The robot now works at a bench with a physical surface and a visible faceplate. A red connector links a specific assertion in the terminal to its copy in the next model request. Most of the architecture still takes the form of boxes and repeated captions. The apron is visible, while the workbench carries the harness label. The opening paragraph misattributes tool choice to the harness, and the proposed change to return 5 is unsupported by the failure alone. This experiment remains a draft.

## Choosing a finished guide for the cutaway

| Anatomy of Context Engineering reference | Who Controls the Harness? reference |
|---|---|
| ![Workbench and evidence trace](menu-plus-guide.png) | ![Robot and leather harness cutaway](menu-selected-guide.png) |

The creative selection kept the robot for the agent, the apron for the harness, and the alert shelf owl for identity. Who Controls the Harness? uses a cutaway to show the runtime. Only the finished reference changed. The prompt above, including the final sentence, was reused verbatim. One independent render for each selection, with no fixed seed.

The new page opens a leather harness beside the worker. Inputs visibly converge on the model, a clearer visual explanation of request assembly than the previous bench and caption strip. The top still resembles a backpack. The shelf owl is recognizable. The assertion and file location repeat in the next request, but the new page mixes the observed failure with an instruction to return 4. The previous context-engineering version visually isolated the returned evidence with a red connector. A failed assertion alone cannot justify a specific edit.
