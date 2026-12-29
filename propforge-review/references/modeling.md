# Exterior game art workflow

1. Block the grip, body and exterior moving pieces as separate objects. Compare side and three-quarter silhouettes before adding details.
2. Use a shallow decorative seam or beveled border to indicate how a cover seats. Give moving objects meaningful origins and name every moving piece. Keep edits in modifiers on the source model.
3. Use a small bevel before worrying about textures. Check that the bevel follows the silhouette under rotating studio light.
4. Put fine scrollwork, lettering and grip patterns in color, roughness or a normal map. Keep mesh geometry for details that change the outline or cast visible shadows. Test readability against a close shot and a game-scale shot.
5. Use the material library to separate paint, steel, wood and gripping surfaces by both color and roughness. Procedural Blender nodes need baking to image textures before using a Roblox SurfaceAppearance. Keep the procedural source and the baked game textures together. Export only the named mesh parts and compare the imported mesh against the source.
6. Save a baseline and candidate. Use the same camera, exposure, resolution and animation position on both. Capture a wide view and a closer view where the issue actually shows.


## Reusable Blender helpers

Import `profile`, `cube` and `add_recess` from `scripts/modeling.py` in Blender's Python environment. Pass the outline in local X/Z coordinates to `profile`. Use `cube` for bounded trim, pads or cutters. Use `add_recess` to keep a cut editable. The cutter is hidden after assignment and remains in the scene so you can restore visibility and adjust it.
