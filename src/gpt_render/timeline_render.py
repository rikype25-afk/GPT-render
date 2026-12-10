"""Render a validated v0.4 multi-shot timeline through one continuous Blender scene."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from .engines.ffmpeg import FFmpegAdapter
from .timeline import validate_timeline


def render_timeline(project_path: str, output_path: str) -> Path:
    project_file = Path(project_path).resolve()
    if not project_file.is_file():
        raise FileNotFoundError(f"Project manifest not found: {project_file}")
    project = json.loads(project_file.read_text(encoding="utf-8"))
    report = validate_timeline(project)
    unsupported = sorted(set(report["engines_routed"]) - {"blender"})
    if unsupported:
        engines = ", ".join(unsupported)
        raise RuntimeError(
            "timeline-render currently supports Blender shots only; "
            f"unsupported engine(s): {engines}"
        )
    blender = shutil.which("blender")
    if not blender:
        raise RuntimeError("Blender is required for timeline-render and must be on PATH.")
    if not FFmpegAdapter().inspect().available:
        raise RuntimeError("FFmpeg is required to encode the rendered timeline.")
    root = Path.cwd()
    script = root / "engines" / "blender" / "timeline_scene.py"
    if not script.is_file():
        raise RuntimeError(f"Blender timeline scene script not found: {script}")
    brief = project["brief"]
    width = int(brief.get("width", 1920))
    height = int(brief.get("height", 1080))
    fps = int(brief["fps"])
    duration = float(brief["duration_seconds"])
    target = Path(output_path).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="rikypee-v04-frames-") as temp:
        frames_dir = Path(temp)
        command = [
            blender, "--background", "--python", str(script), "--",
            "--project", str(project_file),
            "--frames-dir", str(frames_dir),
        ]
        subprocess.run(command, check=True, cwd=root)
        frames = list(frames_dir.glob("frame_*.png"))
        expected = round(duration * fps)
        if len(frames) != expected:
            raise RuntimeError(f"Timeline frame count mismatch: expected {expected}, found {len(frames)}.")
        FFmpegAdapter.encode_sequence(frames_dir / "frame_%04d.png", fps, target)
    return target
