"""Generate an original, standalone Nusantara sea-guardian character in Blender.
Run: blender --background --python tools/blender/generate_sarung_atlas.py
Output: build/Sarung-Atlas-Original.blend, .glb, and .png
This is an independent art prototype; it does not modify or install into any game.
"""
import bpy, math, os
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "build")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def mat(name, color, metallic=0.0, rough=0.45):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = rough
    return m

bronze = mat("Deep sea bronze", (0.12, 0.23, 0.25), 0.72, 0.28)
gold = mat("Warm ceremonial gold", (0.83, 0.49, 0.12), 0.78, 0.25)
cloth = mat("Indigo sarong fabric", (0.035, 0.10, 0.24), 0.05, 0.82)
cloth_hi = mat("Woven turquoise motif", (0.10, 0.68, 0.66), 0.22, 0.48)
skin = mat("Sea-glass teal", (0.10, 0.39, 0.39), 0.22, 0.38)
dark = mat("Shadow details", (0.018, 0.035, 0.052), 0.25, 0.35)

def uv(name, loc, scale, material, seg=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    bpy.ops.object.shade_smooth(); return o

def cube(name, loc, scale, material, bevel=0.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    mod=o.modifiers.new("Soft crafted edges","BEVEL"); mod.width=bevel; mod.segments=3
    return o

def rod(name, a, b, radius, material, vertices=12):
    d=Vector(b)-Vector(a); mid=(Vector(a)+Vector(b))/2
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=d.length, location=mid)
    o=bpy.context.object; o.name=name; o.rotation_mode="QUATERNION"
    o.rotation_quaternion=d.to_track_quat("Z","Y"); o.data.materials.append(material)
    bevel=o.modifiers.new("Edge glint","BEVEL"); bevel.width=0.035; bevel.segments=2
    return o

# Original stylized guardian proportions; no game-client meshes or textures.
uv("Torso | armored sea guardian",(0,0,2.45),(0.67,0.38,0.82),bronze)
uv("Neck",(0,0,3.25),(0.22,0.22,0.25),gold)
uv("Helmet crown",(0,0,3.78),(0.43,0.34,0.42),bronze)
uv("Faceplate",(0,-0.285,3.68),(0.27,0.10,0.22),gold)
for x in (-0.12,0.12): uv("Glowing eye",(x,-0.377,3.72),(0.045,0.025,0.035),cloth_hi,16,8)
for s in (-1,1):
    rod("Crown fin",(s*.22,0,3.88),(s*.48,0,4.30),.075,gold)
    uv("Shoulder pauldron",(s*.73,0,2.95),(.34,.39,.27),gold)
    rod("Upper arm",(s*.78,0,2.80),(s*1.00,0,2.18),.19,bronze)
    uv("Forearm guard",(s*1.03,-.01,2.08),(.22,.25,.36),gold)
    uv("Hand",(s*1.02,-.02,1.78),(.17,.17,.16),skin)
    rod("Leg",(s*.28,0,1.48),(s*.32,0,.55),.22,bronze)
    uv("Boot",(s*.32,-.08,.28),(.27,.40,.22),dark)

# Sarong: tapered, gently flared wrap mesh around hips/thighs.
verts=[]; faces=[]; n=64; rows=8
for j in range(rows+1):
    t=j/rows; z=1.95-1.52*t; radius=.49 + .12*t
    for i in range(n):
        ang=2*math.pi*i/n
        r=radius + .025*math.sin(ang*6 + t*2.5)
        verts.append((r*math.cos(ang), r*.66*math.sin(ang), z + .025*math.sin(ang*3)))
for j in range(rows):
    for i in range(n):
        a=j*n+i; b=j*n+(i+1)%n
        faces.append((a,b,b+n,a+n))
mesh=bpy.data.meshes.new("Sarong woven surface"); mesh.from_pydata(verts,[],faces); mesh.update()
wrap=bpy.data.objects.new("SARONG | indigo wrap",mesh); bpy.context.collection.objects.link(wrap); wrap.data.materials.append(cloth)
for p in mesh.polygons: p.use_smooth=True
solid=wrap.modifiers.new("Fabric thickness","SOLIDIFY"); solid.thickness=.035
sub=wrap.modifiers.new("Soft drape","SUBSURF"); sub.levels=1

# Batik-inspired geometric diamonds around the visible front.
for k in range(13):
    z=.62+k*.085; y=-.34; x=((k%2)*.12)-.06
    motif=uv("Batik lozenge",(x,y,z),(.045,.025,.07),cloth_hi,12,8)
    motif.rotation_euler[1]=.35 if k%2 else -.35
cube("Woven waist sash",(0,-.355,1.91),(1.02,.12,.16),gold,.05)
uv("Sash clasp",(0,-.43,1.91),(.13,.055,.13),cloth_hi,16,10)

# Original ceremonial tide-spear.
rod("Tide spear shaft",(1.23,0,1.75),(1.40,0,4.10),.055,gold)
rod("Spear blade",(1.40,0,4.02),(1.40,0,4.62),.11,cloth_hi,8)
rod("Blade left edge",(1.40,0,4.10),(1.22,0,4.42),.045,gold)
rod("Blade right edge",(1.40,0,4.10),(1.58,0,4.42),.045,gold)

# Stage, camera and studio lighting.
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=2.2, depth=.12, location=(0,0,-.02))
stage=bpy.context.object; stage.name="Display plinth"; stage.data.materials.append(dark)
bev=stage.modifiers.new("Plinth bevel","BEVEL"); bev.width=.08; bev.segments=3
bpy.ops.object.camera_add(location=(6,-10,5.1))
cam=bpy.context.object; cam.name="Showcase camera"
target=Vector((0,0,2.15)); cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.lens=52; bpy.context.scene.camera=cam
for name,loc,power,size,color in [
    ("Key",(4,-5,7),1200,5,(.55,.88,1)),
    ("Fill",(-4,-3,3.5),850,4,(.12,.65,.72)),
    ("Rim",(1,4,5),1500,3,(1,.55,.2))]:
    bpy.ops.object.light_add(type="AREA", location=loc)
    light=bpy.context.object; light.name=name; light.data.energy=power
    light.data.shape="DISK"; light.data.size=size; light.data.color=color
    light.rotation_euler=(Vector((0,0,2.2))-light.location).to_track_quat("-Z","Y").to_euler()

scene=bpy.context.scene
# Support both Ubuntu's Blender 4.0 LTS package and newer Eevee Next releases.
available_engines={item.identifier for item in scene.render.bl_rna.properties["engine"].enum_items}
scene.render.engine="BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in available_engines else "BLENDER_EEVEE"
scene.render.resolution_x=900; scene.render.resolution_y=1100; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.filepath=os.path.join(OUT,"Sarung-Atlas-Original.png")
scene.render.use_file_extension=False
scene.world.color=(.025,.035,.05)
if "AgX" in {item.name for item in scene.view_settings.bl_rna.properties["view_transform"].enum_items}:
    scene.view_settings.view_transform="AgX"

bpy.ops.object.select_all(action="DESELECT")
for o in bpy.context.scene.objects:
    if o.name.startswith(("Torso","Neck","Helmet","Faceplate","Glowing","Crown","Shoulder","Upper","Forearm","Hand","Leg","Boot","SARONG","Batik","Woven","Sash","Tide","Spear","Blade")):
        o.select_set(True)
bpy.context.view_layer.objects.active=wrap

blend_path=os.path.join(OUT,"Sarung-Atlas-Original.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)
# Export full scene as portable glTF binary; fail loudly if exporter is unavailable.
if not hasattr(bpy.ops.export_scene, "gltf"):
    raise RuntimeError("Blender glTF exporter is unavailable")
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"Sarung-Atlas-Original.glb"),
                          export_format="GLB", export_apply=True)
# Render during the same process so the exact expected PNG path is produced.
scene.render.filepath=os.path.join(OUT,"Sarung-Atlas-Original.png")
scene.render.use_file_extension=False
bpy.ops.render.render(write_still=True)
print("SUCCESS: saved standalone Blender scene, GLB, and PNG to", OUT)
