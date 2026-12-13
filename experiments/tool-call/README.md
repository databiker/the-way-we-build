# Illustration trial · Anatomy of a Tool Call

[Rejected first page](first.png) · [Revised candidate](../../guides/anatomy-of-a-tool-call/anatomy-of-a-tool-call.png) · [Research](../../guides/anatomy-of-a-tool-call/source/research.md) · [Actual first request and artwork hashes](actual.json)

The new subject was selected to test whether execution and evidence could be shown as relationships. Two independent investigations compared API messages and studied execution, verification and retries in public documentation. No live service calls. Both a source reviewer and an initial reader asked how an optional MCP server and a separate example of a write fit the application flow. The research was clarified before rendering. The initial reader then identified the role of call IDs and the uncertainty of a lost reply.

## Reproduce the input

The factory and references were frozen at 1a295239ea9e959172272959b8d90bd775fb00eb. From the root of this trial revision run

```sh
python scripts/test_illustration_packet.py
python scripts/illustration_packet.py 'Create the Anatomy of a Tool Call.' guides/anatomy-of-a-tool-call/source/research.md design/characters/robot.png design/objects/apron.png design/objects/desk.png --check experiments/tool-call/actual.json
```

The first prompt and all five actual image files passed. No hidden reader questions were provided. The retry used the same five images and evidence with this one addition immediately after the request

> The previous attempt hid the mechanism in tiny, inaccurate code. Omit code samples. Make the artwork itself reveal who executes the request and how the right result gets back to the model.

No change to the default follows from one retry. Outputs vary. Both examples are AI-generated and the reviews are simulated. This was a trial of the revised handoff on a new subject, not a randomized comparison of factories.

## Visual review

The independent reviewer compared the exports at the width of the Agent and Harness references. The first matched the palette. Cover the prose and its robot appears to do everything. The earlier pages expose a replaceable brain and a permission gate. Here the matching ID was buried in tiny code. The examples also garbled JSON escaping and showed a bare object for Anthropic result content. Reject this version.

The second version separates the model, application and service. The return trip of 15°C is visible without the paragraphs. Matching call_1 in both directions rewards a second look. Use this technique when the reader needs to connect an outgoing request with a particular result. The second strip repeats much of the main drawing. Its return arrow can suggest a compulsory restart. Captions are small at phone width, and the export has top and bottom margins. The robot stands for the model here, a narrower use than the usual whole agent. Hold for editorial review.

## Reader evidence

Separate AI readers saw only their own export first. Each received the same unaided question from the README. The first reader identified the distinction between requesting and completing an operation and noticed differences between APIs. The second reader traced the input checks, service, temperature and matching ID without prompting.

After those replies both received the same application test

> An agent requests two print jobs with the same tool. One reply says “queued,” and one never arrives. What can you tell the user, how do you tell which job is which, and what should you do before trying again? What changes if the missing reply is replaced by a confirmed completion record?

Both matched requests by ID, distinguished queued from unknown, checked job history before retrying and updated only the completed job. The second reader explicitly inferred the potential for duplicate copies. The first page mentions retry risks, the second leaves that reasoning to the reader. Neither trial measures human learning.

## Verified Git blobs

| Attempt | Original | 1122 × 1402 export |
| --- | --- | --- |
| [First](first-original.png) | 2fb9631bee3e0a05297f9ebfcf842bd9f4caa7db | c733d41fa40624f906fec2f859e42dd8fb64b3ae |
| [Revision](../../guides/anatomy-of-a-tool-call/source/anatomy-of-a-tool-call-original.png) | 320e10132898e20c9661a06d534c496586173594 | c2d9839f8deb648431ee84f278b1fc81b29e9547 |
