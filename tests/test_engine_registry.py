from gpt_render.engines.blender import BlenderAdapter
from gpt_render.engines.ffmpeg import FFmpegAdapter
from gpt_render.engines.registry import build_registry
from gpt_render.engines.remotion import RemotionAdapter


def test_registry_exposes_all_seven_engine_families():
    assert set(build_registry()) == {
        "blender", "remotion", "ffmpeg", "threejs",
        "manim", "opencv", "web-animation"
    }


def test_blender_and_remotion_have_render_adapters():
    registry = build_registry()
    assert isinstance(registry["blender"], BlenderAdapter)
    assert isinstance(registry["remotion"], RemotionAdapter)
    assert isinstance(registry["ffmpeg"], FFmpegAdapter)


def test_blender_estimate_reports_frame_count():
    project = {"duration_seconds": 4, "fps": 30, "resolution": "1080p"}
    estimate = BlenderAdapter().estimate(project)
    assert estimate["frames"] == 120
    assert "PNG sequence" in estimate["pipeline"]


def test_remotion_estimate_reports_frame_count():
    project = {"duration_seconds": 6, "fps": 30, "resolution": "1080p"}
    estimate = RemotionAdapter().estimate(project)
    assert estimate["frames"] == 180
    assert "React composition" in estimate["pipeline"]
