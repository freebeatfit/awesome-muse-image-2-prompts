# Meta Muse Image 2.0 facts

Verified facts from Meta's December 16, 2026 launch material and the provider API schema.

| Fact | Detail | Source |
| --- | --- | --- |
| **Release** | Meta released Muse Image 2.0 (alongside Muse Video 2.0) on December 16, 2026 for text-to-image generation and plain-language image editing. | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2), [Meta Model API](https://dev.meta.ai/docs/muse-image) |
| **Prompt length** | The prompt field has no length limit in the API. | [fal `meta/muse-image-2` API](https://fal.ai/models/meta/muse-image-2/api) |
| **Reference images (edit)** | Edit requests accept **1 to 10** reference images in a single call. | [fal `meta/muse-image-2/edit` API](https://fal.ai/models/meta/muse-image-2/edit/api), [Meta Model API](https://dev.meta.ai/docs/muse-image) |
| **Output resolution** | Output size ranges from **262,144 to 4,608,000 pixels** (about 4.6 MP, for example `2560x1792`), with each side a multiple of **16**. | [fal `meta/muse-image-2` API](https://fal.ai/models/meta/muse-image-2/api) |
| **Aspect ratio** | Supports any aspect ratio between **1:4** and **4:1**. | [fal `meta/muse-image-2` API](https://fal.ai/models/meta/muse-image-2/api) |
| **Images per run** | Generates **1 to 10** images per run. | [fal `meta/muse-image-2` API](https://fal.ai/models/meta/muse-image-2/api) |
| **Output formats** | Outputs `jpeg`, `png`, or `webp`. | [fal `meta/muse-image-2` API](https://fal.ai/models/meta/muse-image-2/api) |
| **Preserving size on edits** | On edits, passing the input image's dimensions keeps the output the same size. | [fal `meta/muse-image-2/edit` API](https://fal.ai/models/meta/muse-image-2/edit/api), [Meta Precise Multi-Turn Edit Cookbook](https://dev.meta.ai/docs/cookbook/precise-multi-turn-edit) |
