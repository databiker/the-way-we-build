---
name: write-chapter
description: Draft one Part I chapter of The Way We Build in the established voice from the approved reference texts, chapter evidence and editorial direction. Stop for a reading before editing or publishing.
---

# Write one chapter

Use a fresh writing session for the requested chapter. From the repository root, run the following command with the chapter number in place of 1. Python 3.10 or newer is sufficient.

```sh
python3 .github/skills/write-chapter/brief.py 1
```

Read the complete output before drafting. If a tool truncates it, save it in a temporary directory and read it in sections. A coordinator can provide that same output as a frozen brief in a new session. For later chapters use `--previous FILE` to include the approved preceding second draft when available. The brief identifies the fallback. Treat historical research and examples as source material. The current editorial direction governs.

Write the full chapter for this reader. Choose the opening, pacing, examples and structure yourself. Let the reader follow the mechanism and see what it changes about a decision. Preserve the evidence limits. For technical details outside the evidence, make a separate note for verification. Leave out any invented results or unverified citations.

Return one complete Markdown manuscript and separate source notes identifying what needs checking. Keep the notes and any commentary outside the manuscript. Use the destination the author requests, defaulting to the conversation. Leave the reference chapters, published book and subsequent chapters untouched. Stop for the author's reading. Technical editing and publication are separate work.
