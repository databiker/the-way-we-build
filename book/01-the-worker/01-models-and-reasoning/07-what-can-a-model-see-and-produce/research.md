# Research · What can a model see and produce?

[Guide 01.19](README.md)

Verified 2026-12-08. These are documented capabilities, not a measured model comparison. The picture uses illustrative capability profiles rather than model names or recommendations.

## Input and output are separate capabilities

A modality is a form of information, such as text, images or audio. OpenAI's [Images and vision](https://developers.openai.com/api/docs/guides/images-vision), sections “Overview” and “Analyze images,” separates image analysis producing text from image generation/editing. A concrete current asymmetry is [GPT-6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol), “Modalities”: text input/output, image input only; audio/video unsupported. Its separate “Tools” list includes image generation. Thus an application may offer a capability through another model/tool even when the conversational model does not emit that modality directly. This is an example, not a durable catalog or a claim about every product exposing that model.

## Text, including code

OpenAI's [Code generation](https://developers.openai.com/api/docs/guides/code-generation), opening and “Integrate with coding models,” demonstrates supplied code and a generated textual response. SQL is text written in a programming/query language. Reading/writing code is a capability to evaluate, not a guarantee of correctness or execution. The three profile examples are our teaching synthesis; no universal ranking is asserted.

## Producing images

OpenAI's [Image generation tool](https://developers.openai.com/api/docs/guides/tools-image-generation), opening and “Usage,” documents image generation from a text prompt and optional reference images. A supported mainline model can call a configured image tool; that tool uses an image model. The illustration's image-generating profile depicts the capability, without prescribing one API or suggesting image understanding automatically enables image output.

## Audio and video

OpenAI's [Audio and voice](https://developers.openai.com/api/docs/guides/audio), “Choose another audio workflow,” distinguishes transcription, speech generation and speech-to-speech workflows. Listening, transcription and spoken output should be checked separately. The Sol modality table above explicitly lists video as unsupported; no claim is made about all models' video support. Check the exact model and application for audio/video tasks rather than infer support from image input.

## Capability, tools and access

OpenAI's [Function calling](https://developers.openai.com/api/docs/guides/function-calling), “How it works” and “The tool calling flow,” distinguishes a model's call request from code executed by the application and the returned result. For the synthetic SQL example, requiring an available database tool and an authorized identity is our engineering recommendation. Generated SQL by itself establishes neither execution nor database access. We do not run a query or demonstrate a hands-on exercise here.

## Limits and teaching boundary

The vision guide's “Limitations” warns about small text, graphs, counting and incorrect descriptions. A supported modality means the input/output can be handled, not that the answer is accurate. Model selection by quality, speed and cost belongs to next guide 01.02; the full tool loop and permissions belong to later topics. No material evidence gap remains for this bounded concept.
