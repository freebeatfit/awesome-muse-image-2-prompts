# Meta Muse Image 2.0 Prompt Collection Log

- **Collection Date:** 2026-12-17 (initial launch-day collection following Meta's December 16, 2026 release)
- **Total Prompts:** 43
  - **Published Prompts (verified Muse Image 2.0 with real output images):** 31
  - **Freebeat Original Starter Prompts (no image):** 12
- **Previews Saved:** 31 (`previews/<id>.jpg`, JPEG, max 800 px wide, under 500 KB)

## Sources Checked

| Source | URL | Accepted | Notes |
| --- | --- | ---: | --- |
| **Meta AI Research Launch Blog** | https://research.meta.ai/blog/muse-video2-and-image2 | 12 | Full Muse Image 2 gallery (`gallery-01` through `gallery-12`), verbatim prompts and official output images |
| **Meta Model API Cookbook** | https://dev.meta.ai/docs/cookbook/muse-image-video & https://github.com/meta-models/meta-model-cookbook | 13 | Unabridged `muse-image-2.0` prompts from `01_multi_shot_story`, `02_stage_by_stage_explainer`, `03_single_image_product_ad`, `04_precise_multi_turn_edit`, and `05_muse_code_image_tool` |
| **fal.ai Model Examples** | https://fal.ai/models/meta/muse-image-2/examples & https://fal.ai/models/meta/muse-image-2/edit/examples | 2 | Official `meta/muse-image-2` text-to-image and `meta/muse-image-2/edit` 1-ref edit examples |
| **OpenRouter Model Page** | https://openrouter.ai/meta/muse-image-2 | 2 | Official `meta/muse-image-2-20261216` text-to-image and 1-ref edit examples |
| **Higgsfield Studio Blog** | https://higgsfield.ai/@higgsfield.studio/blogs/put-yourself-into-a-comic-page-muse-image-2-is-now-on-higgsfield | 2 | Two 3-reference comic-page swap edits with verbatim prompts and output pages |
| **Higgsfield Launch Blog & Model Page** | https://higgsfield.ai/blog/muse-2-0-on-higgsfield & https://higgsfield.ai/meta-muse/image-2 | 0 | Launch overview and carousel thumbnails without verbatim prompts (used only to verify strengths and editing patterns) |
| **X / Twitter & Reddit** | Checked via web search, Exa, and `api.fxtwitter.com` | 0 | Announcement posts (`@AIatMeta`, `@OpenRouter`, `@TheRundownAI`, `@arena`, `@testingcatalog`) had no full verbatim Muse Image 2 image prompts attached yet on launch day |
| **Freebeat Originals** | Authored in-repo (`source_type: "original"`, no image) | 12 | Starter prompts built for single-detail edits, 4/6/10-reference compositions, exact typography/layouts, and editorial film looks |

## Per-Category Counts

| Category | Published | Freebeat Originals | Total |
| --- | ---: | ---: | ---: |
| Precise Edits (`precise-edits`) | 8 | 3 | 11 |
| Multi-Image Composition (`multi-image-composition`) | 5 | 3 | 8 |
| Typography & Layouts (`typography-layouts`) | 4 | 3 | 7 |
| Editorial & Portraits (`editorial-portraits`) | 4 | 2 | 6 |
| Cinematic Scenes (`cinematic-scenes`) | 5 | 1 | 6 |
| Landscapes & Interiors (`landscapes-interiors`) | 5 | 0 | 5 |

## Per-Mode Counts

| Mode | Published | Freebeat Originals | Total |
| --- | ---: | ---: | ---: |
| `text-to-image` | 18 | 6 | 24 |
| `edit` (1 ref) | 8 | 3 | 11 |
| `edit` (2–10 refs) | 5 | 3 | 8 |

## Verified Published Entries

| Prompt ID | Creator | Mode | Refs | Source |
| --- | --- | --- | ---: | --- |
| `meta-research-01-desert-delivery` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-02-uyuni` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-03-one-orange` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-04-deadvlei` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-05-kitchen-base` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-06-interpreter-booth` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-07-dakar-tailor` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-08-wrong-platform` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-09-longji-terraces` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-10-drydock-crown` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-11-vermont-foliage` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-research-12-origami-herd` | `@AIatMeta` | `text-to-image` | 0 | [Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) |
| `meta-cookbook-pip-sheet` | `@meta-models` | `text-to-image` | 0 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/keep-characters-on-model) |
| `meta-cookbook-wren-sheet` | `@meta-models` | `text-to-image` | 0 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/keep-characters-on-model) |
| `meta-cookbook-explainer-stage1` | `@meta-models` | `text-to-image` | 0 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/animate-an-explainer) |
| `meta-cookbook-explainer-stage2` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/animate-an-explainer) |
| `meta-cookbook-explainer-stage3` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/animate-an-explainer) |
| `meta-cookbook-explainer-stage4` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/animate-an-explainer) |
| `meta-cookbook-brightwater-sheet` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/single-image-product-ad) |
| `meta-cookbook-brightwater-end-card` | `@meta-models` | `edit` | 2 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/single-image-product-ad) |
| `meta-cookbook-brightwater-opening` | `@meta-models` | `edit` | 2 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/single-image-product-ad) |
| `meta-cookbook-ceramic-turn0` | `@meta-models` | `text-to-image` | 0 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/precise-multi-turn-edit) |
| `meta-cookbook-ceramic-turn1` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/precise-multi-turn-edit) |
| `meta-cookbook-ceramic-turn2` | `@meta-models` | `edit` | 1 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/precise-multi-turn-edit) |
| `meta-cookbook-pips-tea-hero` | `@meta-models` | `edit` | 2 | [Meta Cookbook](https://dev.meta.ai/docs/cookbook/muse-code-image-video-tools) |
| `fal-meridian-magazine` | `@fal` | `text-to-image` | 0 | [fal.ai](https://fal.ai/models/meta/muse-image-2/examples) |
| `fal-burnt-orange-armchair` | `@fal` | `edit` | 1 | [fal.ai](https://fal.ai/models/meta/muse-image-2/edit/examples) |
| `openrouter-winter-storefront` | `@OpenRouter` | `text-to-image` | 0 | [OpenRouter](https://openrouter.ai/meta/muse-image-2) |
| `openrouter-spring-storefront-edit` | `@OpenRouter` | `edit` | 1 | [OpenRouter](https://openrouter.ai/meta/muse-image-2) |
| `higgsfield-comic-page-swap` | `@higgsfield.studio` | `edit` | 3 | [Higgsfield Studio](https://higgsfield.ai/@higgsfield.studio/blogs/put-yourself-into-a-comic-page-muse-image-2-is-now-on-higgsfield) |
| `higgsfield-two-color-comic-swap` | `@higgsfield.studio` | `edit` | 3 | [Higgsfield Studio](https://higgsfield.ai/@higgsfield.studio/blogs/put-yourself-into-a-comic-page-muse-image-2-is-now-on-higgsfield) |
