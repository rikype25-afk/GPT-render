"""Procedural continuous scene for v0.4 multi-shot timeline proof.

This is an integration proof with one persistent stylized robot asset and camera
cuts on one Blender timeline. It is not an AI-generated character or a final
production asset.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def args():
    raw = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--frames-dir", required=True)
    return parser.parse_args(raw)


def mat(name, color, metallic=0.0, roughness=0.42, emission=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission:
        bsdf.inputs["Emission Color"].default_value = (*color, 1)
        bsdf.inputs["Emission Strength"].default_value = emission
    return m


def point_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def add_camera(scene, shot, index):
    framing = shot.get("framing", "medium")
    distances = {"extreme_wide": 9.0, "wide": 7.0, "medium": 5.0, "close": 3.6, "extreme_close": 2.6}
    distance = distances.get(framing, 5.0)
    camera_data = bpy.data.cameras.new("Camera_" + shot["shot_id"])
    camera = bpy.data.objects.new("Camera_" + shot["shot_id"], camera_data)
    scene.collection.objects.link(camera)
    camera.location = (distance * 0.72, -distance, distance * 0.42)
    point_at(camera, (0, 0, 1.25))
    camera.data.lens = 48 if framing in ("wide", "extreme_wide") else 58
    camera.keyframe_insert(data_path="location", frame=shot["start_frame"] + 1)
    camera.location.x *= 0.93
    camera.location.y *= 0.93
    camera.keyframe_insert(data_path="location", frame=shot["end_frame"] + 1)
    marker = scene.timeline_markers.new("CUT_" + shot["shot_id"], frame=shot["start_frame"] + 1)
    marker.camera = camera
    return camera


def main():
    a = args()
    project = json.loads(Path(a.project).read_text(encoding="utf-8"))
    brief = project["brief"]
    shots = project["timeline"]["shots"]
    width, height, fps = int(brief.get("width", 1920)), int(brief.get("height", 1080)), int(brief["fps"])
    total = round(float(brief["duration_seconds"]) * fps)

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.frame_start, scene.frame_end = 1, total
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "Standard"
    scene.world.color = (0.018, 0.025, 0.05)

    shell = mat("Hero_Deep_Cobalt", (0.045, 0.18, 0.55), 0.42, 0.27)
    trim = mat("Hero_Cyan_Emission", (0.04, 0.72, 0.95), 0.25, 0.22, 1.1)
    visor = mat("Hero_Visor", (0.005, 0.025, 0.06), 0.65, 0.12)
    floor = mat("Environment_Midnight", (0.012, 0.02, 0.04), 0.2, 0.48)

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.04))
    bpy.context.object.name = "Persistent_Environment_Floor"
    bpy.context.object.data.materials.append(floor)

    # One persistent hero asset assembled from named primitives.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.78, location=(0, 0, 1.45))
    body = bpy.context.object
    body.name = "HERO_RIKYPEE_BOT_Body"
    body.scale = (0.82, 0.62, 1.0)
    body.data.materials.append(shell)
    body.keyframe_insert(data_path="rotation_euler", frame=1)
    body.rotation_euler.z = math.radians(8)
    body.keyframe_insert(data_path="rotation_euler", frame=total)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.53, 1.72))
    face = bpy.context.object
    face.name = "HERO_RIKYPEE_BOT_Visor"
    face.scale = (0.82, 0.12, 0.3)
    face.data.materials.append(visor)
    bevel = face.modifiers.new("Rounded_Visor", "BEVEL")
    bevel.width, bevel.segments = 0.12, 5
    face.modifiers.new("Weighted_Normals", "WEIGHTED_NORMAL")

    for x in (-0.29, 0.29):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.085, location=(x, -0.665, 1.73))
        eye = bpy.context.object
        eye.name = "HERO_RIKYPEE_BOT_Eye"
        eye.data.materials.append(trim)

    for x in (-0.95, 0.95):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.16, depth=0.62, location=(x, 0, 1.28), rotation=(0, math.radians(90), 0))
        limb = bpy.context.object
        limb.name = "HERO_RIKYPEE_BOT_Arm"
        limb.data.materials.append(shell)
        limb.keyframe_insert(data_path="rotation_euler", frame=1)
        limb.rotation_euler.y += math.radians(18 if x < 0 else -18)
        limb.keyframe_insert(data_path="rotation_euler", frame=total)

    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.43, depth=0.22, location=(0, 0, 0.18))
    base = bpy.context.object
    base.name = "HERO_RIKYPEE_BOT_Base"
    base.data.materials.append(trim)

    for shot in shots:
        add_camera(scene, shot, len(scene.objects))

    bpy.ops.object.light_add(type="AREA", location=(1.5, -4.5, 6))
    key = bpy.context.object
    key.data.energy, key.data.shape, key.data.size = 1000, "DISK", 5
    point_at(key, (0, 0, 1))
    bpy.ops.object.light_add(type="AREA", location=(-4, 1.5, 3))
    rim = bpy.context.object
    rim.data.energy, rim.data.color, rim.data.size = 1300, (0.08, 0.32, 1), 3
    point_at(rim, (0, 0, 1))

    out = Path(a.frames_dir)
    out.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(out / "frame_")
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
