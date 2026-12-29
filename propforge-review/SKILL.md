---
name: propforge-review
description: Build and review exterior fictional weapon props for Roblox in Blender. Use for material selection, seam and silhouette critique, sampled animation intersection checks, controlled before-and-after renders, and visual mesh export.
---

# PropForge Review

Work on a user-authorized copy. Support exterior game art and simulated animation. Keep real-world weapon mechanisms, construction and use outside this workflow.

## Review

1. Identify the intended silhouette, visual style, moving mesh names, intended joint contacts, timeline and the Roblox asset budget. Read [the review rubric](references/review.md).
2. Run the local Blender audit with explicit frame numbers and narrowly scoped contact exceptions. Open the JSON before making claims. Without Blender, review supplied images and mark measurements untested.
3. Inspect two sides, a close-up and any moving pose. Match cameras, lighting and framing for comparisons. Describe what the images show independently of what the audit measured.
4. Report every finding with part, evidence, severity and proposed fix. Include samples and exceptions. A sampled pass covers only those frames. Group multiple instances of the same issue without dropping minor findings.
5. Present fixes for review. Apply them only when requested, preserve the baseline, and rerun the same checks on the edited copy.

## Build

For Blender commands, material setup, the tutorial and FBX export, read [the command guide](references/commands.md). For exterior joints, bevels, engraving, atlases and preview shots, read [the modeling guide](references/modeling.md). The attached recipes generate editable Blender node materials locally.

An empty list of errors does not certify visual quality or imported behavior. Distinguish a Blender check from Roblox Studio testing.
