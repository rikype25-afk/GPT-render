"""Procedural Blender scene for the RIKYPEE engine smoke test."""
import argparse
import math
from pathlib import Path
import bpy
from mathutils import Vector


def parse_args():
    import sys
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--fps", type=int, required=True)
    parser.add_argument("--duration", type=float, required=True)
    parser.add_argument("--frames-dir", required=True)
    return parser.parse_args(args)


def material(name, color, metallic=0.0, roughness=0.4):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def point_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def main():
    args = parse_args()
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = args.width, args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = args.fps
    scene.frame_start, scene.frame_end = 1, max(1, round(args.duration * args.fps))
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"
    scene.world.color = (0.025, 0.035, 0.07)

    hero_mat = material("RIKYPEE_Cobalt", (0.08, 0.32, 0.95), 0.35, 0.24)
    accent_mat = material("RIKYPEE_Cyan", (0.05, 0.85, 0.95), 0.2, 0.25)
    floor_mat = material("Midnight_Floor", (0.018, 0.025, 0.05), 0.15, 0.5)

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -1.15))
    bpy.context.object.name = "Ground"
    bpy.context.object.data.materials.append(floor_mat)

    bpy.ops.mesh.primitive_cube_add(size=1.7, location=(0, 0, 0))
    cube = bpy.context.object
    cube.name = "Animated_Hero_Cube"
    cube.data.materials.append(hero_mat)
    bevel = cube.modifiers.new("Soft_Edges", "BEVEL")
    bevel.width, bevel.segments = 0.12, 5
    cube.modifiers.new("Weighted_Normals", "WEIGHTED_NORMAL")
    cube.rotation_euler = (0.18, 0.2, 0)
    cube.keyframe_insert(data_path="rotation_euler", frame=1)
    cube.rotation_euler.z = math.tau
    cube.rotation_euler.x = 0.18
    cube.rotation_euler.y = 0.2
    cube.keyframe_insert(data_path="rotation_euler", frame=scene.frame_end)
    for fc in cube.animation_data.action.fcurves:
        for key in fc.keyframe_points:
            key.interpolation = "BEZIER"

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.38, location=(1.8, 0, 0.2))
    orb = bpy.context.object
    orb.name = "Accent_Orb"
    orb.data.materials.append(accent_mat)
    orb.location.z = -0.2
    orb.keyframe_insert(data_path="location", frame=1)
    orb.location.z = 0.65
    orb.keyframe_insert(data_path="location", frame=max(2, scene.frame_end // 2))
    orb.location.z = -0.2
    orb.keyframe_insert(data_path="location", frame=scene.frame_end)

    bpy.ops.object.text_add(location=(-1.65, 0.0, 1.25), rotation=(math.radians(70), 0, 0))
    title = bpy.context.object
    title.name = "Title_RIKYPEE"
    title.data.body = "RIKYPEE"
    title.data.align_x = "CENTER"
    title.data.size = 0.72
    title.data.extrude = 0.012
    title.data.materials.append(accent_mat)

    bpy.ops.object.camera_add(location=(4.2, -7.2, 4.1))
    camera = bpy.context.object
    camera.data.lens = 52
    point_at(camera, (0, 0, 0.1))
    scene.camera = camera

    bpy.ops.object.light_add(type="AREA", location=(1.5, -4.0, 5.0))
    key = bpy.context.object
    key.data.energy = 850
    key.data.shape = "DISK"
    key.data.size = 5
    point_at(key, (0, 0, 0))
    bpy.ops.object.light_add(type="AREA", location=(-4.0, 1.5, 2.5))
    rim = bpy.context.object
    rim.data.energy = 1100
    rim.data.color = (0.08, 0.35, 1.0)
    rim.data.size = 3
    point_at(rim, (0, 0, 0))

    scene.render.image_settings.file_format = "PNG"
    frames = Path(args.frames_dir)
    frames.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(frames / "frame_")
    scene.camera.data.dof.use_dof = False
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
