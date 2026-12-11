# When Can a Hook Stop a Tool Call?

Draft experiment. Both runs use the same five original references from main at 934126f38cf5a536a7073fd8649fca9d279fefaa, in the order listed in design/README.md. One independent generation per condition. No seed control. The shared brief and exact added paragraph are below.

| With guide-specific direction | Without guide-specific direction |
|---|---|
| ![Directed](./hook-with-direction.png) | ![Undirected](./hook-without-direction.png) |

The directed image makes the two possible fates of the original concrete. The shorter prompt explains before and after clearly, but repeats that explanation across multiple sections. Both images give the deny reason field as `reason`. The documented field is `permissionDecisionReason`. An empty object defers to ordinary permissions. It does not approve the call. The directed image’s “Allow by default” heading and the undirected image’s final “Allowed” branch blur that distinction. Neither image is ready to publish.

[Microsoft documentation](https://code.visualstudio.com/docs/agent-customization/hooks)

## Shared prompt

Create an original finished portrait illustrated guide for The Way We Build titled “When Can a Hook Stop a Tool Call?” Use the five attached designs for visual language, recognizable objects, warm parchment, watercolor and ink, dark serif headings, blue lettering. Choose a readable composition that teaches the subject itself. Audience: engineers using GitHub Copilot in VS Code. Research: in a trusted project, the Copilot harness emits preToolUse before a tool runs. The project’s command hook receives JSON on stdin including toolName and toolArgs. The script can return a final JSON object on stdout with permissionDecision set to deny and a reason. An empty object means no decision: ordinary permissions still apply. If the tool runs successfully, postToolUse can inspect its result or add context, but cannot reverse the completed action. Concrete case: a tool proposes overwriting the guide's approved illustration; a project rule protects the original. Source: Microsoft, Configure agent hooks in Visual Studio Code. Use accurate, economical labels and no fictional UI.

## Added only in the directed run

Creative direction for this guide: Make the proposed overwrite a work order bearing a gold flower. Put the hook script at a fork before the inspection press: follow the denied work order to an untouched original and the no-decision route through ordinary permissions. Use a small after-action inset for postToolUse, with the already-changed page visible.
