# Awesome FLUX 3.1 Image Prompts

[![Forest-green perfume bottle on black slate](previews/perfume.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=perfume)

[Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

A small collection of image prompts with real previews for product photography, posters, editorial portraits, landscapes and image edits. Current previews were generated on freebeat with **Flux 3 Image**. The workspace uses Flux 3 Image while the FLUX 3.1 Image integration is in progress.

| In this repository | On freebeat |
| --- | --- |
| Read each prompt, preview its output and download the source reference for an edit. | Open the prompt in the composer, choose the model and check the credit cost before generating. |

- Text to image · [Product photography](#product-photography) · [Concert poster](#concert-poster) · [Editorial portrait](#editorial-portrait) · [Coastal landscape](#coastal-landscape)
- Image edit · [Product recolor](#product-recolor)
- Model guide · [Black Forest Labs release notes](https://bfl.ai/blog/flux-3-1/) · [Official model pricing](https://bfl.ai/pricing?category=flux+3.1+image)

<!-- prompts:start -->

### Product photography

[![Product photography](previews/perfume.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=perfume)

**Text to Image · 1:1**

> Forest-green perfume bottle on rough black slate, soft light from the left, bright lines along the glass, tiny drops, luxury still life.

[Try it on freebeat →](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=perfume) · [Open the current tool](https://freebeat.ai/ai-image-generator?model=flux-3-image)

### Concert poster

[![Concert poster](previews/poster.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=poster)

**Text to Image · 4:5**

> Indigo concert poster for a midnight jazz set. Bold cream text “BLUE HOUR” across the top, one orange saxophone silhouette, subtle screenprint grain.

[Try it on freebeat →](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=poster) · [Open the current tool](https://freebeat.ai/ai-image-generator?model=flux-3-image)

### Editorial portrait

[![Editorial portrait](previews/portrait.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=portrait)

**Text to Image · 4:5**

> Editorial portrait of a young cellist in a velvet rust jacket. Eye-level close-up, warm window light, navy rehearsal room, natural skin texture.

[Try it on freebeat →](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=portrait) · [Open the current tool](https://freebeat.ai/ai-image-generator?model=flux-3-image)

### Coastal landscape

[![Coastal landscape](previews/landscape.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=landscape)

**Text to Image · 16:9**

> Wide photograph of a black-sand beach at blue hour. One set of footprints leads toward white surf, a thin seam of coral light on the horizon.

[Try it on freebeat →](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=landscape) · [Open the current tool](https://freebeat.ai/ai-image-generator?model=flux-3-image)

### Product recolor

[![Product recolor](previews/recolor.webp)](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=recolor)

**Image Edit · 1:1**

> Change the green bottle to cobalt blue. Keep the bottle shape, droplets, slate, framing and lighting consistent.

[Try it on freebeat →](https://freebeat.ai/flux-3-1-ai-image-generator?prompt_id=recolor) · [Open the current tool](https://freebeat.ai/ai-image-edit?model=flux-3-image)

Upload the [original reference](previews/perfume.webp) to reproduce this edit.

<!-- prompts:end -->

## Contribute

Submit a prompt with your own preview and the source image for any edit. Add the new entry to [the catalog](data/prompts.json), put the WebP in `previews/`, then run `python3 scripts/publish_catalog.py`. Include the model and settings you actually used. The daily workflow refreshes the gallery from the reviewed catalog.

For Claude Code and Codex, see [SKILL.md](SKILL.md).
