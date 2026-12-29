# Command guide

Commands below are run from the repository root. On Windows, set `$env:BLENDER_PATH` to the Blender executable if it is not on PATH.

```powershell
python propforge.py materials --output ./scratch/propforge-materials.blend
python propforge.py demo --output ./scratch/demo
python propforge.py audit ./scratch/demo/before.blend --config ./scratch/demo/audit.json --report ./scratch/before.json
python propforge.py audit ./scratch/demo/after.blend --config ./scratch/demo/audit.json --report ./scratch/after.json
python propforge.py export ./scratch/demo/after.blend --objects "Body,Accent,MovingCover,Mount" --output ./scratch/after.fbx
```

Open the generated library in Blender or use **File → Append → Material** and add the desired material. These are editable procedural nodes. FBX export moves the geometry and supported material data. It does not translate Blender procedural shaders into Roblox textures.

The audit config accepts a nonempty `objects` list of exact names, a `moving` list within that set, integer `frames`, `max_triangles`, and optional `require_uv`. Each `allowed_contacts` entry has exactly two names under `pair` a nonempty `reason`, and the exact sampled `frames` where the contact is expected. Omitting the frame list exempts that pair across the whole audit. Keep the measured JSON beside the images. Exit code 2 means the audit completed and found issues. Other nonzero results mean the run itself failed.

Use `python propforge.py render candidate.blend --camera Camera --frame 12 --output candidate.png` to render an existing studio camera. The caller chooses and preserves the comparison scene.


For a cover that is allowed to touch its body only at rest, start with this config and substitute the exact mesh names.

```json
{
  "objects": ["Body", "MovingCover", "Mount"],
  "moving": ["MovingCover"],
  "frames": [1, 11, 12, 13],
  "max_triangles": 18000,
  "allowed_contacts": [
    {"pair": ["Body", "MovingCover"], "frames": [1], "reason": "The cover seats at rest."}
  ]
}
```

```powershell
python propforge.py render baseline.blend --camera Camera --frame 12 --output scratch/before.png
python propforge.py render edited-copy.blend --camera Camera --frame 12 --output scratch/after.png
```
