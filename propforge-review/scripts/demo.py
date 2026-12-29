"""Build a reproducible in-game exterior cover demonstration."""
import json
import bpy
from mathutils import Vector
from materials import FAMILIES, make
from modeling import profile, cube

def frame(scene, camera, output):
    scene.camera=camera
    scene.render.filepath=str(output)
    bpy.ops.render.render(write_still=True)

def run(output):
    output.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    paint=make("Field Paint",FAMILIES["Field Paint"][3][7])
    light=make("Field Paint",FAMILIES["Field Paint"][3][2])
    steel=make("Blued Steel",FAMILIES["Blued Steel"][3][3])
    silver=make("Engraving Metal",FAMILIES["Engraving Metal"][3][3])
    body=profile("Body",[(-1.9,.05),(-1.72,.37),(-.92,.30),(-.72,.56),(.93,.56),
        (1.12,.39),(1.54,.36),(1.61,.23),(1.55,.03),(.48,.02),(.30,-.16),
        (-.16,-.16),(-.37,-.58),(-.71,-.58),(-.74,-.42),(-.56,-.05),
        (-.94,-.029),(-1.68,-.20),(-1.88,-.18)],.42,paint)
    accent=cube("Accent",(.84,0,.40),(1.15,.37,.24),light,.06)
    mount=cube("Mount",(.36,-.32,.28),(.23,.18,.34),silver)
    cover=cube("MovingCover",(-.24,-.327,.28),(.55,.16,.29),steel)
    # Keyframes move the exterior cover past a decorative mounting block.
    cover.location.x=0
    cover.keyframe_insert("location",frame=1)
    cover.location.x=.51
    cover.keyframe_insert("location",frame=12)
    cover.location.x=0
    cover.keyframe_insert("location",frame=24)

    for x in (-1.72,-1.61,-1.50,-1.39,-1.28,-1.17):
        cube("Stock Trim",(x,-.222,.095),(.044,.022,.15),steel,.007)
    for x in (.82,.94,1.06,1.18):
        cube("Front Trim",(x,-.217,.211),(.065,.025,.15),silver,.014)
    for x,z in ((-.65,-.29),(-.60,-.19),(-.55,-.09)):
        cube("Grip Trim",(x,-.223,z),(.12,.024,.035),steel,.009)
    cube("Decorative Tail Plate",(-1.82,0,.055),(.11,.47,.36),steel,.03)

    floor=cube("Backdrop",(0,0,-.73),(200,200,.08),steel,0)
    for loc, power, size, tint in [
        ((-2,-4,5),540,4.0,(.75,.89,1)),((3,-1,4),340,2.5,(1,.74,.46)),
        ((0,3,3),685,3,(.53,.69,1))]:
        dat=bpy.data.lights.new("Studio softbox","AREA")
        dat.energy=power
        dat.shape="DISK"
        dat.size=size
        dat.color=tint
        l=bpy.data.objects.new(dat.name,dat)
        scene.collection.objects.link(l)
        l.location=loc
        l.rotation_euler=(-l.location).to_track_quat("-Z","Y").to_euler()
    camera=bpy.data.objects.new("Camera",bpy.data.cameras.new("Camera"))
    scene.collection.objects.link(camera)
    camera.location=(2,-8.5,3.5)
    camera.rotation_euler=(Vector((-.08,0,0))-camera.location).to_track_quat("-Z","Y").to_euler()
    camera.data.type="ORTHO"
    camera.data.ortho_scale=4.62
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.device="CPU"
    scene.cycles.samples=20
    scene.cycles.use_denoising=True
    scene.render.resolution_x=1400
    scene.render.resolution_y=730
    scene.view_settings.view_transform="AgX"
    scene.frame_start=1
    scene.frame_end=24
    scene.frame_set(12)
    bpy.ops.wm.save_as_mainfile(filepath=str(output/"before.blend"),relative_remap=False)
    frame(scene,camera,output/"before.png")
    # Move the decorative mount out of the cover path and leave a visible seam.
    mount.location.x+=.43
    bpy.ops.wm.save_as_mainfile(filepath=str(output/"after.blend"),relative_remap=False)
    frame(scene,camera,output/"after.png")
    config=dict(objects=[o.name for o in (body,accent,cover,mount)], moving=[cover.name],
                frames=[1,6,12,18,24], max_triangles=18000,
                allowed_contacts=[dict(pair=["Body","MovingCover"],frames=[1,6,12,18,24],reason="Exterior cover seats against its body.")])
    (output/"audit.json").write_text(json.dumps(config,indent=2)+"\n",encoding="utf-8")
