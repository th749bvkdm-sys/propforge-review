"""Blender-side entry point for PropForge."""
import sys
from pathlib import Path

import bpy

sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit
import demo
from materials import library


def main():
    action,*args=sys.argv[sys.argv.index("--")+1:]
    if action=="audit":
        return audit.run(*map(Path,args))
    if action=="materials":
        output=Path(args[0])
        output.parent.mkdir(parents=True,exist_ok=True)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        materials=library()
        assert len(materials)==len(set(mat.name for mat in materials))==50
        bpy.ops.wm.save_as_mainfile(filepath=str(output))
    elif action=="demo":
        demo.run(Path(args[0]))
    elif action=="render":
        name,frame,output=args
        dst=Path(output)
        dst.parent.mkdir(parents=True,exist_ok=True)
        scene=bpy.context.scene
        camera=scene.objects.get(name)
        if camera is None or camera.type!="CAMERA":
            raise ValueError(f"Camera not found: {name}")
        scene.frame_set(int(frame))
        demo.frame(scene,camera,dst)
    elif action=="export":
        names,output=args
        dst=Path(output)
        dst.parent.mkdir(parents=True,exist_ok=True)
        bpy.ops.object.select_all(action="DESELECT")
        scene=bpy.context.scene
        for name in names.split(","):
            obj=scene.objects.get(name.strip())
            if obj is None or obj.type!="MESH":
                raise ValueError(f"Mesh not found: {name}")
            obj.select_set(True)
        bpy.ops.export_scene.fbx(filepath=str(dst),use_selection=True,object_types={"MESH"},
                                 use_mesh_modifiers=True,bake_anim=False,add_leaf_bones=False)
    return 0

if __name__=="__main__":
    code=main()
    if code:
        sys.stdout.flush()
        sys.stderr.flush()
        import os
        os._exit(code)
