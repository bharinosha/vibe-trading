<p align="center">
  <a href="https://bharinosha.github.io/ai-image/">
    <img src="docs/assets/banner.svg" alt="AI Image" width="840">
  </a>
</p>

<a href="https://bharinosha.github.io/ai-image/">⬆️ Open the AI Image website</a>

<h1 align="center">AI Image</h1>

<p align="center"><em>AI image toolkit: prompt builder, aspect-ratio presets and a prompt-quality checklist for AI image generators.</em></p>

---

## What it is

**Free and open-source AI image prompt toolkit** — build sharper prompts and upscale the results.

Most people lose quality in two places: the prompt and the post-process. This project covers both — a prompt builder (subject, style, lighting, composition, camera), model presets for popular generators, and a guide to upscaling and enhancing low-resolution images with AI.

## What's inside

- Prompt builder — subject / style / lighting / composition / camera
- Model presets — SDXL, Flux, Midjourney, DALL·E
- Upscaling guide — Real-ESRGAN, Upscayl and other open-source upscalers
- Batch settings for repetitive generations

## Quick start

```bash
git clone https://github.com/bharinosha/ai-image
cd ai-image
python -m ai_image --help
```

## FAQ

**Does it generate images?** — It builds prompts and upscaling recipes; generation happens in your chosen model.
**Is it free?** — Yes — MIT, and it runs locally.
**Which models does it support?** — Presets for the main open and hosted generators; custom presets are easy to add.
