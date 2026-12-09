"""Blender background-render adapter using PNG frames + FFmpeg encoding."""
import shutil
import subprocess
import tempfile
from pathlib import Path

from .base import EngineAdapter
from .ffmpeg import FFmpegAdapter


class BlenderAdapter(EngineAdapter):
    name = "blender"
    executable_names = ("blender",)

    def validate(self, project):
        if not self.inspect().available:
            raise RuntimeError("Blender is required. Install Blender and ensure 'blender' is on PATH.")
        if not project.get("scene_script") and not project.get("blend_file"):
            raise RuntimeError("Blender project needs scene_script or blend_file.")
        for key in ("scene_script", "blend_file"):
            if project.get(key) and not Path(project[key]).is_file():
                raise RuntimeError(f"Blender input file not found: {project[key]}")
        if not FFmpegAdapter().inspect().available:
            raise RuntimeError("FFmpeg is required to encode Blender image sequences to MP4.")

    def estimate(self, project):
        result = super().estimate(project)
        result["pipeline"] = "Blender background render → PNG sequence → FFmpeg H.264"
        result["frames"] = round(project["duration_seconds"] * project["fps"])
        return result

    def render(self, project, output):
        self.validate(project)
        target = Path(output).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        repo_root = Path.cwd()
        with tempfile.TemporaryDirectory(prefix="gpt-render-frames-") as temp:
            frames_dir = Path(temp)
            if project.get("scene_script"):
                script = Path(project["scene_script"]).resolve()
                command = ["blender", "--background", "--python", str(script)]
            else:
                blend_file = Path(project["blend_file"]).resolve()
                script = repo_root / "scripts" / "blender_render.py"
                command = ["blender", "--background", str(blend_file), "--python", str(script)]
            command += [
                "--", "--width", str(project.get("width", 1920)),
                "--height", str(project.get("height", 1080)),
                "--fps", str(project["fps"]),
                "--duration", str(project["duration_seconds"]),
                "--frames-dir", str(frames_dir),
            ]
            subprocess.run(command, check=True, cwd=repo_root)
            frames = sorted(frames_dir.glob("frame_*.png"))
            if not frames:
                raise RuntimeError("Blender finished but produced no PNG frames.")
            expected = round(float(project["duration_seconds"]) * int(project["fps"]))
            if len(frames) != expected:
                raise RuntimeError(f"Blender frame count mismatch: expected {expected}, found {len(frames)}.")
            FFmpegAdapter.encode_sequence(frames_dir / "frame_%04d.png", project["fps"], target)
        return target
