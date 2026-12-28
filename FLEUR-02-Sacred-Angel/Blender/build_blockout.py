import bpy, math
from mathutils import Vector

# FLEUR-02 illustrative clothing blockout.
# Generic proportions only; NOT a game-ready model or character replacement.
COL = "FLEUR-02_BLOCKOUT"
old = bpy.data.collections.get(COL)
if old:
    for o in list(old.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(old)
collection = bpy.data.collections.new(COL)
bpy.context.scene.collection.children.link(collection)

def link_obj(o):
    for c in list(o.users_collection): c.objects.unlink(o)
    collection.objects.link(o)
    return o

def material(name, color, metallic=0.0, rough=0.4):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    if bs:
        bs.inputs["Base Color"].default_value = (*color, 1)
        bs.inputs["Metallic"].default_value = metallic
        bs.inputs["Roughness"].default_value = rough
    return m

white = material("F02_Pure_White", (0.98,0.98,0.95))
ivory = material("F02_Ivory", (0.88,0.83,0.72))
gold = material("F02_Pale_Gold", (0.72,0.55,0.28), 0.75, 0.26)
silver = material("F02_Ice_Silver", (0.62,0.69,0.80), 0.8, 0.24)
veil = material("F02_Veil", (0.78,0.84,0.94), 0.0, 0.24)

def sphere(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat); return link_obj(o)

def torus(name, loc, major, minor, mat):
    bpy.ops.mesh.primitive_torus_add(major_segments=48, minor_segments=10,
        location=loc, major_radius=major, minor_radius=minor)
    o=bpy.context.object; o.name=name; o.data.materials.append(mat); return link_obj(o)

def tapered(name, a, b, r1, r2, mat, verts=8):
    a,b=Vector(a),Vector(b); direction=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2,
        depth=direction.length, location=(a+b)/2)
    o=bpy.context.object; o.name=name
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=direction.to_track_quat('Z','Y')
    o.data.materials.append(mat); return link_obj(o)

# Convention: front is -Y, Z is vertical. These are illustrative placeholders.
sphere("F02_Bodice_Left",(-0.17,0,1.55),(0.19,0.12,0.22),white)
sphere("F02_Bodice_Right",(0.17,0,1.55),(0.19,0.12,0.22),white)
sphere("F02_Bodice_Waist",(0,0.015,1.27),(0.27,0.11,0.28),ivory)
torus("F02_Collar_Trim",(0,-0.01,1.76),0.17,0.016,gold)
torus("F02_Waist_Belt",(0,0,1.06),0.25,0.022,gold)
sphere("F02_Waist_Gem",(0,-0.12,1.06),(0.06,0.03,0.08),silver)
tapered("F02_Central_Ornament",(0,-0.13,1.60),(0,-0.13,1.34),0.012,0.05,gold,6)

# Layered radial skirt panels.
for layer,(z0,z1,r,mat) in enumerate([(1.02,0.32,0.60,ivory),(0.99,0.18,0.76,veil),(0.96,0.10,0.86,white)]):
    for i in range(12):
        a=2*math.pi*i/12
        top=(math.sin(a)*0.22, math.cos(a)*0.12, z0)
        bottom=(math.sin(a)*r, math.cos(a)*r*0.55, z1)
        tapered(f"F02_Skirt_L{layer+1}_{i+1:02d}",bottom,top,0.012,0.07,mat,4)

# Light shoulder feather accents and trailing veil strips.
for side in (-1,1):
    for i in range(3):
        x=side*(0.34+i*0.035); z=1.72-i*0.07
        tapered(f"F02_Feather_{side}_{i}",
            (x+side*0.13,-0.01,z+0.05),(x-side*0.04,-0.02,z-0.07),
            0.01,0.045,white,6)
    sphere(f"F02_Shoulder_Flower_{side}",(side*0.35,-0.05,1.68),(0.08,0.04,0.08),gold)
    tapered(f"F02_Back_Veil_{side}",(side*0.20,0.10,1.55),(side*0.45,0.20,0.35),
            0.015,0.07,veil,6)
    torus(f"F02_Ankle_Trim_{side}",(side*0.22,0,0.08),0.07,0.01,gold)

for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        area.spaces.active.shading.color_type='MATERIAL'
bpy.ops.object.select_all(action='DESELECT')
for o in collection.objects: o.select_set(True)
bpy.context.view_layer.objects.active=next(iter(collection.objects),None)
print("FLEUR-02 blockout created. Calibrate to a legally obtained target mesh before production.")
