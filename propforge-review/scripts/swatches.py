"""Render the five material families in the order of the catalog."""
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from materials import library

output=Path(sys.argv[sys.argv.index("--")+1])
output.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
for i,material in enumerate(library()):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=.42,
                                         location=(i%10-4.5,2-i//10,.15))
    obj=bpy.context.object
    obj.data.materials.append(material)
    for p in obj.data.polygons:
        p.use_smooth=True

camera=bpy.data.objects.new("Catalog Camera",bpy.data.cameras.new("Catalog Camera"))
scene.collection.objects.link(camera)
camera.location=(0,-2.8,13)
camera.rotation_euler=(-camera.location).to_track_quat("-Z","Y").to_euler()
camera.data.type="ORTHO"
camera.data.ortho_scale=10.3
scene.camera=camera
world=bpy.data.worlds.new("Soft Grey")
world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.096,.115,.153,1)
scene.world=world

for loc,power,size in [((-3,-3,7),1500,5),((4,2,6),1000,4),((0,4,3),650,4)]:
    light=bpy.data.lights.new("Studio Softbox","AREA")
    light.energy=power
    light.size=size
    obj=bpy.data.objects.new(light.name,light)
    scene.collection.objects.link(obj)
    obj.location=loc
    obj.rotation_euler=(-Vector(loc)).to_track_quat("-Z","Y").to_euler()

scene.render.engine="CYCLES"
scene.cycles.device="CPU"
scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.render.resolution_x=1680
scene.render.resolution_y=840
scene.view_settings.view_transform="AgX"
scene.render.filepath=str(output.resolve())
bpy.ops.render.render(write_still=True)
