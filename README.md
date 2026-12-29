<p align="center">
  <img src="docs/images/cover.png" alt="PropForge Review — Blender game art toolkit" width="100%">
</p>

<p align="center"><strong>Shape the prop. Refine the surface. Review the movement.</strong></p>
<p align="center">An open-source Blender workflow for Roblox creators, with Codex and Claude Code.</p>
<p align="center">
  <a href="#start-building">Get started</a> ·
  <a href="docs/materials.md">50 materials</a> ·
  <a href="docs/gallery.md">View the gallery</a> ·
  <a href="docs/case-study.md">Inspect a measured review</a> ·
  <a href="https://github.com/th749bvkdm-sys/propforge-review/releases/latest">Download</a>
</p>

## From material preview to finished presentation

The founder's net-launcher game prop gains worn field paint, rope detail, readable markings, and distinct metal and rubber surfaces. The supplied sheets show different views and lighting. The finished sheet also includes three net animation poses.

**Before · Material preview**

[![Net launcher before texturing, with profile and assembly details](docs/images/net-before.jpg)](docs/images/net-before.jpg)

**After · Textured presentation**

[![Net launcher with weathered surfaces, rope detail and animation poses](docs/images/net-after.jpg)](docs/images/net-after.jpg)

[Explore all 12 sheets →](docs/gallery.md)

Three before-and-after studies, an engraved brass lever-action prop, two elephant-prop finish variants, motion sheets and a scoped-air preview. Each study is grouped by prop and stage.

## A practical artist's toolkit

| Create | Review | Deliver |
| --- | --- | --- |
| 50 editable materials across five surface families. Exterior modeling helpers for profiles, bevels, trim and live recesses. | Named mesh-pair findings with sampled frames. A visual rubric for silhouette, seams, edge highlights and material readability. | Matched studio renders, an editable Blender library and selected-mesh FBX export. |

The assistant explains each finding and proposes an edit for review. The Blender scripts provide evidence you can inspect alongside the images.

## Start building

Requires **Python 3.10+** and **Blender**. Verified on Windows with Blender 5.3. Set the environment variable BLENDER_PATH to the Blender executable if needed.

Clone the repository and choose the installer for your assistant.

~~~powershell
git clone https://github.com/th749bvkdm-sys/propforge-review.git
cd propforge-review
~~~

<details open>
<summary><strong>Install for Codex</strong></summary>

~~~powershell
python install.py codex --project C:/path/to/your/project
~~~

</details>

<details>
<summary><strong>Install for Claude Code</strong></summary>

~~~powershell
python install.py claude --project C:/path/to/your/project
~~~

</details>

Open the destination project in your assistant. Try this prompt.

> Use propforge-review to inspect my fictional Roblox prop. Review the silhouette, surface definition and exterior joints. Check the named moving pieces at the specified frames, explain every finding and propose fixes. Keep the baseline for comparison.

[Follow the first-review walkthrough →](docs/getting-started.md)

## Materials with an editable source

![Fifty material swatches, arranged by family](docs/images/materials.png)

**Walnut · Blued steel · Engraving metal · Leather · Field paint**

Every preset exposes material colors, pattern direction, scale, roughness and micro-surface controls. Append a material from the bundled Blender library, adjust it on your model, and preserve the editable source when you bake game textures.

[Browse every preset](docs/materials.md) · [Download the Blender library](propforge-review/assets/propforge-materials.blend)

## Evidence beside the artwork

The reproducible cover demonstration detected mesh overlap at frames **6, 12 and 18**. After reseating the adjacent mount, the revised file passed the five sampled frames under its recorded cover-to-body contact exception.

[Read the case study](docs/case-study.md) · [Before report](docs/before.json) · [After report](docs/after.json)

A sampled result covers its listed frames. Triangle-surface checks can flag touching faces and can miss full containment. Visual judgment and Roblox Studio import need their own review.

## Project notes

**Founded by MAHER NAIF** · [@th749bvkdm-sys](https://github.com/th749bvkdm-sys)

The library, skill instructions and local tools are available for modification and contribution. When reporting a problem, include the Blender version, command, relevant mesh names and sampled frames so the maintainer can reproduce it.

[Command guide](propforge-review/references/commands.md) · [Modeling guide](propforge-review/references/modeling.md) · [Review rubric](propforge-review/references/review.md) · [Contributing](CONTRIBUTING.md)

Code and documentation use the [MIT License](LICENSE). Generated original material assets use CC BY 4.0. Founder-supplied portfolio images have their own display permission. [Asset credits](ASSETS.md)
