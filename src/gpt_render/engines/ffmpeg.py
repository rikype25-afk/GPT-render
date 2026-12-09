"""FFmpeg encoding and verification helpers."""
import subprocess
from pathlib import Path
from .base import EngineAdapter


class FFmpegAdapter(EngineAdapter):
    name = "ffmpeg"
    executable_names = ("ffmpeg",)

    def validate(self, project):
        if not self.inspect().available:
            raise RuntimeError("FFmpeg is required. Install it and ensure 'ffmpeg' is on PATH.")

    @staticmethod
    def encode_sequence(frames_pattern, fps, output):
        target = Path(output).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-hide_banner", "-y", "-framerate", str(fps),
            "-i", str(frames_pattern), "-an", "-c:v", "libx264",
            "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(target)
        ]
        subprocess.run(cmd, check=True)
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError("FFmpeg did not produce a valid MP4 output")
        return target

    def render(self, project, output):
        self.validate(project)
        sizes = {"720p": (1280, 720), "1080p": (1920, 1080), "1440p": (2560, 1440), "4k": (3840, 2160)}
        width, height = sizes[project.get("resolution", "1080p")]
        width, height = project.get("width", width), project.get("height", height)
        fps, duration = project["fps"], float(project["duration_seconds"])
        target = Path(output).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-hide_banner", "-y", "-f", "lavfi", "-i",
            f"color=c=0x101522:s={width}x{height}:r={fps}:d={duration}",
            "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(target)
        ]
        subprocess.run(cmd, check=True)
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError("FFmpeg did not produce a valid output file")
