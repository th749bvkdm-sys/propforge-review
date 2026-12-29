# PropForge Review

Build cleaner fictional weapon props for Roblox. PropForge Review gives Codex and Claude Code a common Blender workflow, an editable library of 50 materials, and a mesh audit you can run locally.

**Founder** [@th749bvkdm-sys](https://github.com/th749bvkdm-sys)

## Before and after

The founder's net-launcher game prop progresses from a clean material preview to a textured presentation with worn field paint, readable markings, rope detail and distinct metal and rubber surfaces. The supplied sheets show different views and lighting. The finished sheet also shows the net at three animation positions.

| Before — material preview | After — textured presentation |
| --- | --- |
| ![Net-launcher material preview with side views and close-ups](docs/images/net-before.jpg) | ![Textured net launcher with weathered paint and three net animation poses](docs/images/net-after.jpg) |

Open the [before sheet](docs/images/net-before.jpg) and [after sheet](docs/images/net-after.jpg) at full size to inspect the details.

## Founder showcase

These supplied game-art renders illustrate the project's material and presentation targets.

| Pump-action game prop | Scoped game prop |
| --- | --- |
| ![Black pump-action prop with ribbed wood and shell holder close-ups](docs/images/pump-showcase.jpg) | ![Scoped walnut game prop with receiver and stock close-ups](docs/images/scoped-showcase.jpg) |

The [reproducible mesh-audit case study](docs/case-study.md) includes its own [before report](docs/before.json) and [after report](docs/after.json). Those measurements apply to the generated cover demonstration.

## Install

Requires Python 3.10+ and Blender. The tested environment is Windows with Blender 5.3. Set `BLENDER_PATH` if Blender is not on your PATH. The assistant host provides AI critique. Geometry checks and material generation run locally.

```powershell
git clone https://github.com/th749bvkdm-sys/propforge-review.git
cd propforge-review
python install.py codex --project C:/path/to/your/project
python install.py claude --project C:/path/to/your/project
```

Open that project in your chosen host and mention `propforge-review` when requesting an exterior prop review. The installed copy includes the Blender scripts and material library. When working from the cloned repository, use these commands.

```powershell
python propforge.py demo --output scratch/demo
python propforge.py audit scratch/demo/before.blend --config scratch/demo/audit.json --report scratch/before.json
python propforge.py audit scratch/demo/after.blend --config scratch/demo/audit.json --report scratch/after.json
```

The first audit exits with code 2 when it detects the staged flaw. Inspect the reports to see which frames and mesh pairs were checked. A sampled pass covers the checked frames, and Roblox Studio import needs its own check.

## Materials

[Browse the 50 presets](docs/materials.md) across walnut, blued steel, engraving metals, leather and field paint. The [Blender library](propforge-review/assets/propforge-materials.blend) contains editable node graphs marked as assets. To add a material to an existing file, use **File → Append → Material** in Blender.

Use the [command guide](propforge-review/references/commands.md) for renders and FBX export, the [modeling guide](propforge-review/references/modeling.md) for exterior details, and the [review rubric](propforge-review/references/review.md) for material and movement feedback.

## License

Code and documentation are MIT. Original demonstration images and generated material assets are CC BY 4.0. The four founder-supplied portfolio images are displayed with authorization and excluded from the reusable asset license. See [asset credits](ASSETS.md).
