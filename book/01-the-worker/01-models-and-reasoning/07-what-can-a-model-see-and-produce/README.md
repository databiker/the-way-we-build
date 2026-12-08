# What can a model see and produce?

**Guide ID:** 01.19

**Status:** Illustrated draft

![Three illustrative capability profiles compare text and code input/output, text plus image input producing a written apple description, and a prompt with an optional reference image producing a new apple image. A separate SQL strip shows that running a query requires an application, a tool and approved access.](01.19-model-inputs-and-outputs.png)

A model's **input** is what it receives; its **output** is what it generates. The supported forms of information—text, images, audio or video—are called **modalities**. Check each direction separately. A model may accept an image and answer in words without being able to generate an image itself. “Multimodal” means it handles more than one form; it does not promise every form in both directions. [Image understanding and generation](https://developers.openai.com/api/docs/guides/images-vision)

Read the three panels from top to bottom. The text model receives a question and SQL, a language for querying data, then writes an explanation and code. Code is text too: a model can help read or write it, although whether it does that well is another question. The vision model receives a question and an apple picture, then writes “A red apple.” The image model receives a drawing request, optionally with a reference picture, then produces a new image. These are illustrative capability combinations, not three exhaustive model classes. [Working with code](https://developers.openai.com/api/docs/guides/code-generation) · [Generating images](https://developers.openai.com/api/docs/guides/tools-image-generation)

For example, OpenAI's GPT-6.1 Sol documentation lists image **input only**, text input and output, and image generation as a separate supported **tool**. An application can combine a conversational model with an image-generating model through that tool. The application's overall features therefore need not be the direct outputs of a single model. Check the current model specification and what your application actually exposes. [Model modalities and tools](https://developers.openai.com/api/docs/models/gpt-6.1-sol)

The lower strip draws another boundary. Writing `SELECT 1;` creates query text. To run it, the surrounding application must invoke an available database tool using an identity with the required access. The model may request the call; the application executes it and returns its result. A model's ability to write SQL grants no database permission and proves no query ran. [How tool calls work](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow)

Match the task to the required direction: explaining a supplied screenshot needs image input and text output; creating a painted illustration needs image output; drafting a query needs code-writing ability. Audio tasks also differ: making a transcript needs audio input and text output, while spoken replies need audio output. Check video support separately as well; accepting a still image does not establish support for a recording. [Audio workflows](https://developers.openai.com/api/docs/guides/audio) · [Example modality specification](https://developers.openai.com/api/docs/models/gpt-6.1-sol)

Support is a starting condition, not a guarantee of accuracy. Vision can misread small text or graph details, and generated code still needs checking. Once the required inputs and outputs are supported, the next question is which model performs the task well enough at an acceptable speed and cost. [Vision limitations](https://developers.openai.com/api/docs/guides/images-vision#limitations)

**Match what goes in, what comes out, and what the environment can do.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next: Choose the right model](../08-choose-the-right-model/README.md)
