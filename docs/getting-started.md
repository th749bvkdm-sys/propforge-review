# Your first PropForge review

Start with the generated example to see the report format before checking your own prop.

## Create the example

Run from the cloned repository root.

~~~powershell
python propforge.py demo --output scratch/demo
~~~

This creates a baseline file, a corrected copy, matching renders and an audit configuration.

## Read the first findings

~~~powershell
python propforge.py audit scratch/demo/before.blend --config scratch/demo/audit.json --report scratch/before.json
~~~

Exit code 2 means the audit completed and found issues. In the example, the report identifies the moving cover and adjacent mount at frames 6, 12 and 18.

## Compare the correction

~~~powershell
python propforge.py audit scratch/demo/after.blend --config scratch/demo/audit.json --report scratch/after.json
~~~

Open both images and inspect the mount's position. The same camera, light setup and frame make the visible change easier to judge.

## Apply the workflow to your model

Save a baseline and a separate working file. Choose exact mesh names and sample frames around the motion's tightest gaps. Add intended-contact exceptions only for the frames where they apply. Use the configuration example in the [command guide](../propforge-review/references/commands.md).

Ask your assistant to read the report, inspect the renders and explain each proposed edit. After an approved edit, repeat the same checks and capture the comparison.

## Add a material

In Blender, choose **File → Append**, open the bundled library, enter its **Material** folder and select a preset. Assign it to your mesh and adjust the named nodes in the Shader Editor.

Procedural nodes remain editable in Blender. Bake the surface to image maps for your Roblox material workflow and verify the result after importing the game asset.

[Material catalog](materials.md) · [Review rubric](../propforge-review/references/review.md) · [Back to the toolkit](../README.md)
