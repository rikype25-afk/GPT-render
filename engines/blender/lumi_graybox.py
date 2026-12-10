"""Build a deterministic gray-box blockout of Lumi for THE LAST LITTLE STAR.

Run with:
  blender -b -noaudio --python engines/blender/lumi_graybox.py

Outputs:
  output/lumi-graybox-v1.0.png
  output/lumi-graybox-v1.0.blend

This is a proportion/silhouette prototype, not a final sculpt, fur groom, or rig.
"""
import bpy
import math
import os
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

# Start from a clean scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    pass

def mat(name, color, metallic=0.0, roughness=0.55, emission=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    return m

teal = mat("Lumi | teal blockout", (0.035, 0.34, 0.39))
teal_light = mat("Lumi | muzzle and belly", (0.32, 0.72, 0.69))
ear_inner = mat("Lumi | ear inner", (0.82, 0.43, 0.36))
amber = mat("Lumi | amber iris", (0.95, 0.42, 0.055), roughness=0.28)
dark = mat("Lumi | pupil", (0.018, 0.025, 0.035), roughness=0.18)
white = mat("Lumi | eye catchlight", (1.0, 0.96, 0.82), emission=0.25)
gold = mat("Lumi | chest star", (1.0, 0.58, 0.08), metallic=0.15, emission=1.2)
ground = mat("Studio | ground", (0.16, 0.18, 0.21))

def uv(name, loc, scale, material, rot=(0, 0, 0), segments=32, rings=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.rotation_euler = rot
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    return o

# Body silhouette: compact pear-shaped torso, oversized head, short limbs.
uv("Lumi_Body_Blockout", (0, 0, 1.15), (0.72, 0.53, 0.92), teal)
uv("Lumi_Head_Blockout", (0, -0.015, 2.22), (0.82, 0.62, 0.72), teal)
uv("Lumi_Belly", (0, -0.505, 1.18), (0.47, 0.09, 0.65), teal_light)
uv("Lumi_Muzzle", (0, -0.58, 2.02), (0.34, 0.12, 0.20), teal_light)

# Medium rounded leaf-like ears; upright but soft, not oversized.
for side, label in [(-1, "L"), (1, "R")]:
    uv(f"Lumi_Ear_{label}", (side * 0.70, 0.0, 2.60), (0.29, 0.22, 0.43),
       teal, rot=(0, side * math.radians(12), side * math.radians(17)))
    uv(f"Lumi_Ear_Inner_{label}", (side * 0.72, -0.195, 2.61), (0.16, 0.045, 0.27),
       ear_inner, rot=(0, side * math.radians(12), side * math.radians(17)))

# Eyes face the -Y direction. Amber iris and dark pupils are layered ellipsoids.
for side, label in [(-1, "L"), (1, "R")]:
    x = side * 0.31
    uv(f"Lumi_EyeWhite_{label}", (x, -0.565, 2.30), (0.225, 0.095, 0.275), white)
    uv(f"Lumi_Iris_{label}", (x, -0.648, 2.29), (0.155, 0.055, 0.195), amber)
    uv(f"Lumi_Pupil_{label}", (x, -0.695, 2.29), (0.085, 0.035, 0.135), dark)
    uv(f"Lumi_Catchlight_{label}", (x - 0.045, -0.728, 2.37), (0.035, 0.018, 0.045), white)

# Small nose.
uv("Lumi_Nose", (0, -0.704, 2.05), (0.075, 0.045, 0.05), ear_inner)

# Short arms and legs.
for side, label in [(-1, "L"), (1, "R")]:
    uv(f"Lumi_Arm_{label}", (side * 0.67, -0.02, 1.38), (0.20, 0.24, 0.48),
       teal, rot=(0, side * math.radians(12), side * math.radians(18)))
    uv(f"Lumi_Leg_{label}", (side * 0.34, -0.02, 0.35), (0.22, 0.28, 0.39), teal)
    uv(f"Lumi_Foot_{label}", (side * 0.34, -0.20, 0.13), (0.25, 0.34, 0.14), teal_light)

# Short curled tail represented by a small tapered curve behind the body.
curve = bpy.data.curves.new("Lumi_Short_Curled_Tail", "CURVE")
curve.dimensions = "3D"
curve.resolution_u = 24
curve.bevel_depth = 0.105
curve.bevel_resolution = 4
spline = curve.splines.new("BEZIER")
spline.bezier_points.add(2)
for p, co in zip(spline.bezier_points, [(0.0, 0.43, 0.76), (0.24, 0.68, 0.82), (0.30, 0.58, 1.02)]):
    p.co = co
    p.handle_left_type = "AUTO"
    p.handle_right_type = "AUTO"
tail = bpy.data.objects.new("Lumi_Tail_Short", curve)
bpy.context.collection.objects.link(tail)
tail.data.materials.append(teal)

# Five-point star emblem on chest, facing the camera.
verts = []
for i in range(10):
    a = math.pi / 2 + i * math.pi / 5
    r = 0.22 if i % 2 == 0 else 0.095
    verts.append((r * math.cos(a), -0.605, 1.72 + r * math.sin(a)))
mesh = bpy.data.meshes.new("Lumi_Chest_Star_Mesh")
mesh.from_pydata(verts, [], [tuple(range(10))])
mesh.materials.append(gold)
star = bpy.data.objects.new("Lumi_Chest_Star", mesh)
bpy.context.collection.objects.link(star)
solid = star.modifiers.new("Soft emblem thickness", "SOLIDIFY")
solid.thickness = 0.045
bevel = star.modifiers.new("Rounded emblem edge", "BEVEL")
bevel.width = 0.025
bevel.segments = 3

# Ground, camera, and soft studio lighting.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.02))
bpy.context.object.name = "Studio_Ground"
bpy.context.object.data.materials.append(ground)

def area(name, loc, energy, size, color):
    bpy.ops.object.light_add(type="AREA", location=loc)
    light = bpy.context.object
    light.name = name
    light.data.energy = energy
    light.data.shape = "DISK"
    light.data.size = size
    light.data.color = color
    light.rotation_euler = (Vector((0, 0, 1.45)) - light.location).to_track_quat("-Z", "Y").to_euler()

area("Key_Softbox", (4, -5, 6), 700, 5.0, (0.78, 0.91, 1.0))
area("Fill_Softbox", (-4, -3, 3.5), 420, 4.0, (0.55, 0.85, 1.0))
area("Rim_Softbox", (1.5, 3.0, 4.5), 850, 3.0, (0.35, 0.85, 1.0))

bpy.ops.object.camera_add(location=(4.3, -8.5, 3.0))
camera = bpy.context.object
camera.name = "Lumi_Graybox_Camera"
target = Vector((0, 0, 1.48))
camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.type = "ORTHO"
camera.data.ortho_scale = 4.8
bpy.context.scene.camera = camera

scene = bpy.context.scene
# Select an engine exposed by this Blender build.
engine_ids = {item.identifier for item in scene.render.bl_rna.properties["engine"].enum_items}
if "BLENDER_EEVEE_NEXT" in engine_ids:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
elif "BLENDER_EEVEE" in engine_ids:
    scene.render.engine = "BLENDER_EEVEE"
else:
    # Workbench is a deterministic fallback for a geometry/proportion preview.
    scene.render.engine = "BLENDER_WORKBENCH"
if hasattr(scene, "eevee") and hasattr(scene.eevee, "taa_render_samples"):
    scene.eevee.taa_render_samples = 32
scene.render.resolution_x = 960
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUT, "lumi-graybox-v1.0.png")
scene.render.film_transparent = False
scene.world.color = (0.12, 0.12, 0.12)
scene.view_settings.view_transform = "AgX"

# Save editable source scene, then render one still for proportion review.
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "lumi-graybox-v1.0.blend"))
bpy.ops.render.render(write_still=True)
print("LUMI_GRAYBOX_OK")
