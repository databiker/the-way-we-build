# How Does an AI Agent Read a File?

Ask an agent to “read lines 2–3 of README.md” or ask “How do I set up the project?” Both questions could bring the same two lines to the model. Only the first tells the agent where to look.

![A direct file read and a search by meaning both bring the Installation heading and npm ci to the model. Below, three PDF examples show text extraction, optical character recognition and page images.](how-does-an-ai-agent-read-a-file.png)

## When you know the location

The model can request a file through a tool. The software running the tool checks access, opens the file and returns the requested text. The agent software includes that result in the next model call. A large file may take several calls to read.

Three operations are easy to confuse. Watch what happens to the heading in the illustration.

| Operation | What it does |
| --- | --- |
| Decode | Interprets stored bytes as characters. In UTF-8, the byte `0x23` gives you `#`. |
| Parse | Applies the rules of a format. A Markdown parser recognizes `# Installation` as a top-level heading. |
| Split | Chooses a boundary for a passage. Keeping the heading with `npm ci` tells a search system what the command is for. |

A simple text reader can stop after decoding. The model can interpret the Markdown itself.

## When you know the question

An **embedding** is a list of numbers that locates a passage in a space learned by a model. Think of coordinates on a map with many more directions. The four numbers on each slip are illustrative. No single number stands for “installation.”

Before search, the system stores each passage’s coordinates alongside its text or a pointer to it. At search time it computes compatible coordinates for the question. “Set up” and “installation” can land near each other even though they share no words. The search system uses that proximity to rank candidates, then looks up the words attached to the winning matches.

**The system gets the exact command from the source text.** It never has to reconstruct `npm ci` from the coordinates. A nearby passage might describe a different project, so check the path and heading.

There’s also a shortcut. If you know the exact phrase `npm ci`, a text search can locate matching lines without embeddings. An agent can search first, then open the surrounding lines to check for prerequisites.

## When the file is a PDF

A page can look like a table while the file stores individual words at different positions. A parser may recover every word and still pair a value with the wrong column. A scan may contain only pixels, so optical character recognition (OCR) estimates the letters. For a chart or table, a model with vision can also inspect a rendered page alongside the extracted text.

## How much did the model see?

Ask for the path, the line range or page number, and the passage that supports the answer. If you can inspect the tool result, check for a partial-read notice. In the drawing, lines 2–3 establish the installation command. They tell you nothing about a required software version that might appear on line 1.

[See how the passage fits into the rest of the model request in Anatomy of Context Engineering.](../anatomy-of-context-engineering/README.md)

## Sources

- [Claude Code tools reference](https://code.claude.com/docs/en/tools-reference) documents file ranges, partial reads and text search.
- [OpenAI’s embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) explains vector representations and similarity.
- [Azure AI Search hybrid search overview](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) shows how keyword and vector results can be combined.
- [pypdf’s text extraction guide](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) explains PDF layout and scanned pages.
- [OpenAI’s file input guide](https://developers.openai.com/api/docs/guides/file-inputs) describes how PDF text and page images can reach a model together.
