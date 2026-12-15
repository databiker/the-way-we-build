# Chapter 2 · Production record

**Illustrated chapter · December 14, 2026.** [Read the chapter](README.md) · [Working contents and issue map](https://github.com/databiker/the-way-we-build/pull/672) · [Book intent](../../../README.md#why-this-book-exists)

## Reader question

*How do we decide what information a model needs to do its work?*

The [opening chapter](../01-a-machine-that-predicts/README.md) ends with the input an engineer can change. Follow one decision from its information requirements to its measured outcome. Keep the question intact if a new finding changes the outline.

- [#398](https://github.com/databiker/the-way-we-build/issues/398) asks, “Is everything in the chat or project already in front of the model? Who chose what went in first? Can I reorder what it reads?” Separate delivery time, location in a request and instruction priority. The [earlier investigation](https://github.com/databiker/the-way-we-build/issues/660) suggests scoring the first proposal separately from review.
- [#431](https://github.com/databiker/the-way-we-build/issues/431) asks, “More room sounds better. When will it help, and what will stay the same?” Separate fitting the same request into different limits from changing which material gets sent.
- [#459](https://github.com/databiker/the-way-we-build/issues/459) asks, “How do we measure the effectiveness of context?” Distinguish a verified change in the message from an improvement in the work. Leave detailed evaluation design for Chapter 13.

## What informed this draft

The [four prior reports](https://github.com/databiker/the-way-we-build/tree/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research) were produced for [the separate article pilot](https://github.com/databiker/the-way-we-build/issues/661). This chapter draws on them without advancing that pilot or rerunning its four methods. Shared papers count as one study each. We checked the primary sources linked in the chapter and ran the comparison below.

| Prior investigation | Decision for the chapter |
| --- | --- |
| [Research Atlas](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/research-atlas/report.md) | Check the three file viewer results against Table 3 in SWE-agent. Describe them as a choice about tool output. The search was still finding new work. |
| [Gemini workflow](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/gemini/report.md) | Preserve the controlled comparisons. Leave out the fictional CSV project. Show why having enough room and using the information are different questions. |
| [DeerFlow workflow](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/deerflow/log.md) | Reproduce the lost passage. Add a second brief of the same length with the opposite direction, compare the actual rendered bytes, then repeat with a narrower selection. |
| [Last30Days](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/last30days/report.md) | The native search returned no usable items. Its separate examples suggested inspecting the first call after a change. They cannot establish prevalence. |

The file viewer study and the long-document study ask different questions on different tasks. The first changes how much of a file an agent can see at a time. The second compares supplying long inputs with retrieval. Neither establishes an ideal length. The application, the model and the cost of missing evidence all matter.

## Reproduce the comparison

Save these two pinned files with their original UTF-8 bytes and LF line endings. The replay checks both file hashes before rendering.

- [input.md](https://raw.githubusercontent.com/databiker/the-way-we-build/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/input.md) contains the 27-question brief. The comparison uses the section from the heading for #398 to the heading for #449, excluding the latter.
- [mini.yaml](https://raw.githubusercontent.com/SWE-agent/mini-swe-agent/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml) contains the observation template. The [formatter](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L78-L111) renders it. The [adapter](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/litellm_model.py#L64-L85) removes the separate raw copy. We inspected those functions and the [agent’s loop](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/default.py#L130-L157).

In a Python environment with Jinja2 3.1.6 and PyYAML 6.0.2, run [replay.py](replay.py) with the two downloaded files.

```sh
python3 replay.py input.md mini.yaml
```

Observed locally with the pinned files. Each line ending in a digest reports the UTF-8 byte count and SHA-256 of the rendered content, including its JSON structure.

```text
Source: 10674 characters. Section: 1094.
First 5000, last 5000, omitted 674.
Edit starts at zero-based offset 5642.
full A     10278 bytes  b6572a611ed18529b00a3dc18c43500c5ea07c2790ddbb97b4a5a4f73d20c32c
full B     10278 bytes  b6572a611ed18529b00a3dc18c43500c5ea07c2790ddbb97b4a5a4f73d20c32c
section A   1145 bytes  9d1e5ea28a88f00f7b3da9091a94c93f6cca787e53886b2c9119a44a9fdeb850
section B   1145 bytes  95999d77d488e70f188b57e869fb0b07fde7739dc9e339af479371215c55963e
```

**What ran.** We supplied the template with a simulated successful read containing the actual source text. We replaced one 21-character phrase at offsets 5,642 through 5,662. The formatter omitted offsets 5,000 through 5,673, counting from zero. Both whole-file results matched byte for byte. Both focused results recovered their source sections exactly when decoded.

**Limits.** We ran the original template locally and inspected the surrounding implementation. No provider request, model response, attention pattern, token usage, cost or success rate was measured. The brief mentions timing elsewhere, so an answer might be plausible even with the exercise missing. Equal formatted content establishes that this channel conveyed no difference between versions. Other inputs could still reveal the edit.

## Review scope

The [text review](reviews/text.md) covers the [manuscript before illustration](https://github.com/databiker/the-way-we-build/blob/a9df17103559ed4231a720b2330253fa046d475b/book/chapters/02-what-the-machine-sees/README.md) with SHA-256 `807e357bbd8a1cf8a04f324d1dc312f2817142242a2c8c5982deb56c88b24939`. The final chapter replaces the call table with a diagram and adds two more diagrams covering omission and timing.

The [artwork review](reviews/artwork.md) records the eleven scenes, reference assets, diagram revisions and final visual, technical and editorial checks. The [assembled reader check](reviews/reader.md) includes the unassisted reading, a new application, a changed fact, the targeted retest and independent grading. The reader associated the watch and enlarged desk with a loss that extra capacity could not repair. A question about who packed the envelope led us to name the application in the owl’s dialogue. The diagram carries the exact details of the exchange.

All reviewers were models. The [acceptance record](acceptance.json) binds the final chapter, replay, diagrams, scenes, page design and evidence. Browser checks run separately on the Pages build.
