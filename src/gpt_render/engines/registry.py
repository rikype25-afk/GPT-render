"""Registry for all seven supported engine families."""
from .base import EngineAdapter
from .ffmpeg import FFmpegAdapter


class RuntimeProbe(EngineAdapter):
    def __init__(self, name, executables):
        self.name = name
        self.executable_names = executables


def build_registry():
    return {
        "blender": RuntimeProbe("blender", ("blender",)),
        "remotion": RuntimeProbe("remotion", ("node", "npm")),
        "ffmpeg": FFmpegAdapter(),
        "threejs": RuntimeProbe("threejs", ("node", "npm")),
        "manim": RuntimeProbe("manim", ("manim",)),
        "opencv": RuntimeProbe("opencv", ("python", "python3")),
        "web-animation": RuntimeProbe("web-animation", ("node", "npm")),
    }
