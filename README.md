# PropForge Review

Build cleaner fictional weapon props for Roblox. PropForge Review gives Codex and Claude Code a common Blender workflow, an editable library of 50 materials, and a mesh audit you can run locally.

**Founder** [@th749bvkdm-sys](https://github.com/th749bvkdm-sys)

## Before and after

Both renders use the same camera, frame, and light setup. In the first pass the moving exterior cover crosses an adjacent mounting block. In the second pass the block is reseated outside the sampled travel path.

| Before | After |
| --- | --- |
| ![Exterior cover intersecting its adjacent mount](docs/images/before.png) | ![Exterior cover clear of its adjacent mount](docs/images/after.png) |

Read the [case study](docs/case-study.md), [before report](docs/before.json) and [after report](docs/after.json). Use the render to see the joint and the reports to check coverage.

## Founder showcase

This project grew out of the WeaponsV2 game-art workflow. These portfolio renders show its material and presentation targets. The reproducible audit above is a separate release example.

| WeaponsV2 profile | WeaponsV2 detail |
| --- | --- |
| ![Scoped game prop from the founder's source project](docs/images/weapons-v2-profile.png) | ![Wood, metal and optic detail from WeaponsV2](docs/images/weapons-v2-detail.png) |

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

Code and documentation are MIT. Original demonstration images and generated material assets are CC BY 4.0. The two WeaponsV2 portfolio images are shown with the founder's authorization and excluded from the asset license. See [asset credits](ASSETS.md).
