"""Small Blender helpers for exterior game-prop modeling."""
import bpy

def profile(name, points, depth, material, bevel=.045):
    n = len(points)
    verts = [(x,y,z) for y in (-depth/2,depth/2) for x,z in points]
    faces = [tuple(reversed(range(n))),tuple(range(n,2*n))]
    faces.extend((i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    obj = bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(material)
    rounded = obj.modifiers.new("Highlight Bevel","BEVEL")
    rounded.width = bevel
    rounded.segments = 4
    obj.modifiers.new("Face Normals","WEIGHTED_NORMAL")
    return obj

def cube(name, center, dimensions, mat, bevel=.035):
    x,y,z=center
    w,d,h=dimensions
    obj=profile(name, [(x-w/2,z-h/2),(x+w/2,z-h/2),(x+w/2,z+h/2),(x-w/2,z+h/2)],
                d,mat,bevel)
    obj.location.y=y
    return obj

def add_recess(part, cutter):
    """Leave a live exterior recess in the editable scene."""
    modifier = part.modifiers.new("Exterior Recess", "BOOLEAN")
    modifier.operation = "DIFFERENCE"
    modifier.solver = "EXACT"
    modifier.object = cutter
    cutter.display_type = "WIRE"
    cutter.hide_render = True
    cutter.hide_set(True)
    return modifier
