"""Evaluate the selected meshes at explicit scene frames."""
import itertools
import json

import bpy
from mathutils.bvhtree import BVHTree


def run(config_path, report_path):
    config = json.loads(config_path.read_text(encoding="utf-8"))
    names = config.get("objects", [])
    moving = set(config.get("moving", []))
    frames = config.get("frames", [])
    if (not names or len(set(names)) != len(names) or not moving.issubset(names)
            or not frames or any(type(frame) is not int for frame in frames)
            or len(set(frames)) != len(frames)):
        raise ValueError("Supply distinct objects and frames, with moving names within objects.")
    exceptions = {}
    for item in config.get("allowed_contacts", []):
        pair = tuple(sorted(item["pair"]))
        reason = item["reason"].strip()
        if len(pair) != 2 or len(set(pair)) != 2 or not set(pair).issubset(names) or not reason:
            raise ValueError("A contact exception needs two selected object names and a reason.")
        applies = set(item.get("frames", frames))
        if not applies or not applies.issubset(frames):
            raise ValueError("Contact exception frames must be a subset of sampled frames.")
        exceptions.setdefault(pair, set()).update(applies)

    scene = bpy.context.scene
    findings = []
    checked = {}
    used_images = {}
    seen = set()

    def finding(code, objects, frame=None, **details):
        key = (code, tuple(objects), details.get("image"))
        if frame is not None:
            record = checked.setdefault(key, dict(code=code, objects=objects, frames=[]))
            record["frames"].append(frame)
        elif key not in seen:
            seen.add(key)
            findings.append(dict(code=code, objects=objects, **details))

    objects = {}
    for name in names:
        obj = scene.objects.get(name)
        if obj is None or obj.type != "MESH":
            finding("mesh_missing", [name])
            continue
        objects[name] = obj
        for material in obj.data.materials:
            if material is None or material.node_tree is None:
                continue
            for node in material.node_tree.nodes:
                if node.type == "TEX_IMAGE" and (image := node.image):
                    used_images[image.name] = image

    for name, image in sorted(used_images.items()):
        if image.source == "FILE" and not image.packed_file:
            from pathlib import Path
            path = Path(bpy.path.abspath(image.filepath, library=image.library))
            if not path.is_file():
                finding("image_missing", [], image=name)

    limit = config.get("max_triangles", 32000)
    triangle_counts = {}
    original = scene.frame_current
    try:
        for frame in frames:
            scene.frame_set(frame)
            depsgraph = bpy.context.evaluated_depsgraph_get()
            trees = {}
            total = 0
            for name, obj in objects.items():
                evaluated = obj.evaluated_get(depsgraph)
                mesh = evaluated.to_mesh()
                try:
                    mesh.calc_loop_triangles()
                    triangles = list(mesh.loop_triangles)
                    total += len(triangles)
                    if not triangles:
                        finding("empty_mesh", [name], frame)
                        continue
                    if any(t.area <= 1e-10 for t in triangles):
                        finding("degenerate_triangle", [name], frame)
                    if any(mesh.materials[p.material_index] is None
                           for p in mesh.polygons if p.material_index < len(mesh.materials)) or (
                               not mesh.materials or any(p.material_index >= len(mesh.materials)
                                                         for p in mesh.polygons)):
                        finding("material_missing", [name], frame)
                    if config.get("require_uv", False) and mesh.uv_layers.active is None:
                        finding("uv_missing", [name], frame)
                    verts = [evaluated.matrix_world @ v.co for v in mesh.vertices]
                    trees[name] = BVHTree.FromPolygons(verts, [tuple(t.vertices) for t in triangles],
                                                        all_triangles=True)
                finally:
                    evaluated.to_mesh_clear()
            triangle_counts[frame] = total
            if total > limit:
                finding("triangle_budget", [], frame)
            for pair in itertools.combinations(sorted(trees), 2):
                if moving and not moving.intersection(pair):
                    continue
                if frame not in exceptions.get(pair, ()) and trees[pair[0]].overlap(trees[pair[1]]):
                    finding("mesh_overlap", list(pair), frame)
    finally:
        scene.frame_set(original)
    findings.extend(checked.values())
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(dict(
        status="issues" if findings else "sampled_pass",
        sampled_frames=frames, objects=names, moving=sorted(moving),
        exceptions=config.get("allowed_contacts", []), max_triangles=limit,
        triangles_by_frame=triangle_counts, findings=findings,
        limitations=["Samples only the listed frames.",
                     "Triangle overlap can flag touching surfaces and can miss full containment.",
                     "Visual quality and Roblox import require separate review."]), indent=2)+"\n",
        encoding="utf-8")
    return 2 if findings else 0
