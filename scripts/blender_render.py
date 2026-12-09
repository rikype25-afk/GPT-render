"""Apply common render settings to an existing .blend file and render PNG frames."""
import argparse
import bpy
from pathlib import Path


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


def main():
    args = parse_args()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else scene.render.engine
    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = args.fps
    scene.frame_start = 1
    scene.frame_end = max(1, round(args.duration * args.fps))
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    frames = Path(args.frames_dir)
    frames.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(frames / "frame_")
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
