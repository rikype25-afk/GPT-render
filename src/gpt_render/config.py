"""Project manifest loading and validation."""
import json
from pathlib import Path

SUPPORTED_ENGINES = {"blender", "remotion", "ffmpeg", "threejs", "manim", "opencv", "web-animation"}
RESOLUTIONS = {"720p": (1280, 720), "1080p": (1920, 1080), "1440p": (2560, 1440), "4k": (3840, 2160)}


class ProjectConfigError(ValueError):
    pass


def load_project(path):
    p = Path(path)
    if not p.is_file():
        raise ProjectConfigError(f"Project manifest not found: {p}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ProjectConfigError(f"Invalid JSON in {p}: {exc}") from exc
    validate_project(data)
    return data


def validate_project(data):
    required = ("project_name", "engine", "fps", "duration_seconds", "output")
    missing = [key for key in required if key not in data]
    if missing:
        raise ProjectConfigError("Missing required fields: " + ", ".join(missing))
    engine = str(data["engine"]).lower()
    if engine not in SUPPORTED_ENGINES:
        raise ProjectConfigError(f"Unsupported engine '{engine}'. Choose: {', '.join(sorted(SUPPORTED_ENGINES))}")
    if not isinstance(data["fps"], int) or not 1 <= data["fps"] <= 120:
        raise ProjectConfigError("fps must be an integer from 1 to 120")
    duration = data["duration_seconds"]
    if not isinstance(duration, (int, float)) or not 0 < duration <= 3600:
        raise ProjectConfigError("duration_seconds must be greater than 0 and at most 3600")
    resolution = str(data.get("resolution", "1080p")).lower()
    if resolution not in RESOLUTIONS:
        raise ProjectConfigError(f"Unsupported resolution '{resolution}'")
    width, height = data.get("width", RESOLUTIONS[resolution][0]), data.get("height", RESOLUTIONS[resolution][1])
    if not isinstance(width, int) or not isinstance(height, int) or width < 16 or height < 16 or width % 2 or height % 2:
        raise ProjectConfigError("width and height must be even integers of at least 16")
    if engine == "blender" and not data.get("scene_script") and not data.get("blend_file"):
        raise ProjectConfigError("Blender projects require scene_script or blend_file")
    if engine == "remotion" and not data.get("project_dir"):
        raise ProjectConfigError("Remotion projects require project_dir")
