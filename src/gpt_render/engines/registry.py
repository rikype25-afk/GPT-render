"""Registry for all supported engine adapters."""
from .base import EngineAdapter
from .blender import BlenderAdapter
from .ffmpeg import FFmpegAdapter
from .remotion import RemotionAdapter


class RuntimeProbe(EngineAdapter):
    """Honest placeholder for an engine whose production adapter is pending."""
    def __init__(self, name, executables):
        self.name = name
        self.executable_names = executables

    def render(self, project, output):
        raise RuntimeError(
            f"The {self.name} runtime can be detected, but its production adapter "
            "is not implemented in this release."
        )


def build_registry():
    return {
        "blender": BlenderAdapter(),
        "remotion": RemotionAdapter(),
        "ffmpeg": FFmpegAdapter(),
        "threejs": RuntimeProbe("threejs", ("node", "npm")),
        "manim": RuntimeProbe("manim", ("manim",)),
        "opencv": RuntimeProbe("opencv", ("python", "python3")),
        "web-animation": RuntimeProbe("web-animation", ("node", "npm")),
    }
