# Illustration brief · 01.37

The learner has met Copilot, read the name-display fixture, and inspected a possible edit. They can now distinguish a check running successfully from a check covering the requested behavior. Feedback and the actual Copilot repair assignment follow later.

Answer: choose expected answers from the request independently of the proposed implementation, compare actual results with those answers, and inspect which cases actually ran on the saved candidate. A full-name test can pass while the requested empty-last-name case remains wrong. After a repair both cases must be checked again; passing them is evidence for these cases, not every possible name.

The pictured original request is to display exactly Ada when the last name is empty, while keeping Ada Lovelace for a full name. The original function always joins first name, one space and last name. Thus the full-name output matches, but the empty-last-name output has an extra trailing space.

Use a broad comparison ledger as the dominant teaching object. A smaller successful existing-check slip refers only to the full-name row. Draw expected and actual text side by side, with the extra trailing space made visible by a labeled magnifying inset. Keep the pictured run an authored illustration of the original program, not an interface capture. A short lower note connects this diagnosis to checking again after a repair. The expected column comes from the request, not from copying the actual column.

Production route: complete original storybook illustration using the built-in image generator. Preserve the returned original PNG bytes. Canonical supporting copy remains editable Markdown; no editable illustration layers are claimed. No product screenshot is needed because this page teaches evidence comparison rather than interface recognition.

Original oracle revision: `3976dc261979d320a66e569eddbff72b856e1c18`.
- `design/references/reasoning-effort-slide.webp`: master identity.
- `design/references/parquet-slide.png`: technical comparison and readable labels.
- `design/references/data-lake-slide.webp`: inspected for the shared scenic treatment.

Actual master and technical-comparison files are supplied to image generation. No later generated guide is a style oracle. Exact generation instructions are retained separately in `prompt.txt`.
